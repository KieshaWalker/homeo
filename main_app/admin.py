from django.contrib import admin
from .models import UserProfile, Habit, JournalEntry, DailyCheckIn, CaloricIntake
# Register your models here.
admin.site.register(UserProfile)
admin.site.register(Habit)
admin.site.register(JournalEntry)
admin.site.register(DailyCheckIn)
admin.site.register(CaloricIntake)
