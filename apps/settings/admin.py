from django.contrib import admin

# Register your models here.
from .models import Setting
admin.site.register(Setting)
admin.site.site_header = "Настройки сайта"
admin.site.site_title = "Админ-панель настроек"
admin.site.index_title = "Панель управления настройками"

from .models import Student
admin.site.register(Student)