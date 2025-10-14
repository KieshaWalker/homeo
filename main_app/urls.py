from django.urls import path
from . import views # Import views to connect routes to view functions

urlpatterns = [
    path('', views.home, name='home'),  # Home page
    path('about/', views.about, name='about'),  # About page
    path('contact/', views.contact, name='contact'),  # Contact page
    path('profile/', views.user_profile, name='user_profile'),  # User profile page

]

## future paths 
    # path('habits/', views.habit_list, name='habit_list'),  # List of habits
    # path('habits/<int:habit_id>/', views.habit_detail, name='habit_detail'),  # Habit detail
    # path('journal/', views.journal_entries, name='journal_entries'),  # Journal entries
    # path('checkin/', views.daily_check_in, name='daily_check_in'),  # Daily check-in
    # path('caloric-intake/', views.caloric_intake, name='caloric_intake'),  # Caloric intake tracking