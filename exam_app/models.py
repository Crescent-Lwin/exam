from django.db import models
from django.utils import timezone

class Song(models.Model):
    title = models.CharField(max_length=200)
    artist = models.CharField(max_length=200)
    album = models.CharField(max_length=200, blank=True, null=True)
    duration = models.CharField(max_length=10, blank=True, null=True)
    audio_file = models.FileField(upload_to='music/')
    cover_image = models.ImageField(upload_to='covers/', blank=True, null=True)
    uploaded_at = models.DateTimeField(default=timezone.now)
    play_count = models.IntegerField(default=0)
    
    class Meta:
        ordering = ['-uploaded_at']
    
    def __str__(self):
        return f"{self.title} - {self.artist}"
    
    def increment_play_count(self):
        self.play_count += 1
        self.save()
