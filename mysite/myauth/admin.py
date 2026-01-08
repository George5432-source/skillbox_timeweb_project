from django.contrib import admin

from django.contrib import admin
from django.db.models import QuerySet
from django.http import HttpRequest

from .models import Profile




@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ("user", "bio", "agreement_accepted", "avatar")
    search_fields = ["user__username"]


