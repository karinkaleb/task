from django.contrib import admin

from .models import City, House, Street

admin.site.register([City, Street, House])
