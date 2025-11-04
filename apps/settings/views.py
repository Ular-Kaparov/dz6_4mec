from django.shortcuts import render

# Create your views here.
from .models import Setting
def site_settings(request):
    settings = Setting.objects.first()
    return render(request, 'index.html', {'settings': settings})