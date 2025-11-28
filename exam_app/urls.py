from django.urls import path
from . import views

urlpatterns = [
    path('', views.player, name='player'),
    path('library/', views.library, name='library'),
    path('upload-page/', views.upload_page, name='upload_page'),
    path('upload/', views.upload_song, name='upload_song'),
    path('play/<int:song_id>/', views.play_song, name='play_song'),
    path('delete/<int:song_id>/', views.delete_song, name='delete_song'),
]