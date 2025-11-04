from django.db import models

# Create your models here.
class Setting(models.Model):
    logo = models.ImageField(upload_to='settings/', verbose_name='Logo')
    site_name = models.CharField(max_length=255)
    site_logo = models.ImageField(upload_to='logos/')
    phon = models.CharField(max_length=20)
    address = models.TextField(verbose_name='Address')
    time = models.CharField(max_length=100, verbose_name='Working Hours')
    title = models.CharField(max_length=255, verbose_name='Site Title')
    meta_description = models.TextField(verbose_name='Meta Description')
    image = models.ImageField(upload_to='settings/', verbose_name='Favicon')
    text = models.TextField(verbose_name='Banner Text')


    def __str__(self):
        return self.site_name
    
    class Meta:
        verbose_name = 'Setting'
        verbose_name_plural = 'Settings'