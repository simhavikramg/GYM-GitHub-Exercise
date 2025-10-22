from django.contrib import admin
from .models import Activity  # Assuming you have an Activity model defined in models.py

admin.site.register(Activity)  # Register the Activity model with the admin site