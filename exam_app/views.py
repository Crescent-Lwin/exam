from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.db.models import Q
from .models import Song

def player(request):
    ## main page ##
    songs = Song.objects.all()
    current_song_id = request.session.get('current_song_id')
    current_song = None
    
    if current_song_id:
        try:
            current_song = Song.objects.get(id=current_song_id)
        except Song.DoesNotExist:
            pass
    elif songs.exists():
        current_song = songs.first()
        request.session['current_song_id'] = current_song.id
    
    recent_songs = songs[:10]
    
    return render(request, 'player.html', {
        'songs': recent_songs,
        'current_song': current_song,
        'total_songs': songs.count(),
    })

def library(request):
    """Library page showing all songs"""
    from django.core.paginator import Paginator
    
    search_query = request.GET.get('search', '')
    page_number = request.GET.get('page', 1)
    
    songs = Song.objects.all()
    
    if search_query:
        songs = songs.filter(
            Q(title__icontains=search_query) | 
            Q(artist__icontains=search_query) |
            Q(album__icontains=search_query)
        )
    
    #pagination
    paginator = Paginator(songs, 12)
    page_obj = paginator.get_page(page_number)
    
    return render(request, 'library.html', {
        'songs': page_obj,
        'page_obj': page_obj,
        'search_query': search_query,
        'total_songs': songs.count(),
    })

def upload_page(request):
    """Dedicated upload page"""
    return render(request, 'upload.html', {
        'total_songs': Song.objects.count(),
    })

def upload_song(request):
    """Handle song upload"""
    if request.method == 'POST':
        title = request.POST.get('title')
        artist = request.POST.get('artist')
        album = request.POST.get('album', '')
        audio_file = request.FILES.get('audio_file')
        cover_image = request.FILES.get('cover_image')
        
        if title and artist and audio_file:
            Song.objects.create(
                title=title,
                artist=artist,
                album=album,
                audio_file=audio_file,
                cover_image=cover_image
            )
            messages.success(request, f'「{title}」が正常にアップロードされました！')
            return redirect('upload_page')
        else:
            messages.error(request, '必須項目（タイトル、アーティスト、音声ファイル）を入力してください！')
            return redirect('upload_page')
    
    return redirect('upload_page')

def play_song(request, song_id):
    """Play a specific song"""
    song = get_object_or_404(Song, id=song_id)
    song.increment_play_count()
    request.session['current_song_id'] = song.id
    
    #referer to redirect back
    referer = request.META.get('HTTP_REFERER', '/')
    return redirect(referer)

def delete_song(request, song_id):
    if request.method == 'POST':
        song = get_object_or_404(Song, id=song_id)
        song_title = song.title
        
        #delete files
        if song.audio_file:
            song.audio_file.delete()
        if song.cover_image:
            song.cover_image.delete()
        
        song.delete()
        messages.success(request, f'「{song_title}」削除されました！')
    
    referer = request.META.get('HTTP_REFERER', '/')
    return redirect(referer)