from django.contrib import admin
from .models import employer

# Register your models here.

class EmloyerAdmin(admin.ModelAdmin):
    list_display = ("firt_name", "last_name", "joined_date",)

admin.site.register(employer,EmloyerAdmin)

