from django.shortcuts import render
from .models import *
from django.http import HttpResponse

# Define the home view function
def home(request):
    return render(request, 'base.html')
# Define the about view function
def about(request):
    return render(request, 'about.html')
# Define the contact view function
def contact(request):
    return render(request, 'contact.html')

def user_profile(request):
    habits = Habit.objects.all()
    journal_entries = JournalEntry.objects.filter(user__in=habits.values('user'))
    daily_check_ins = DailyCheckIn.objects.filter(user__in=habits.values('user'))
    caloric_intakes = CaloricIntake.objects.filter(user__in=habits.values('user'))
    return render(request, 'habit_index.html', {
        'habits': habits,
        'journal_entries': journal_entries,
        'daily_check_ins': daily_check_ins,
        'caloric_intakes': caloric_intakes
    })

