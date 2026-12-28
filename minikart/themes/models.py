from django.db import models

# Create your models here.
class SiteSettings(models.Model):
    banner=models.ImageField(upload_to='media/site/')
    caption=models.TextField()

    def __str__(self) -> str:
        return self.caption[:50] if self.caption else f"Banner #{self.pk}"
    
    