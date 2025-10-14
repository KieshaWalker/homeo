from django.db import models

# Create your models here.

# Example model for a User Profile
class UserProfile(models.Model):
    user_name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    bio = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.user_name
    
# Example model for a Habit
class Habit(models.Model):
    user = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name
    
# Example model for a Journal Entry
class JournalEntry(models.Model):
    user = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    entry_date = models.DateField()
    content = models.TextField()

    def __str__(self):
        return f"Journal Entry for {self.user.user_name} on {self.entry_date}"  
    
# Example model for a Daily Check-In
class DailyCheckIn(models.Model):
    user = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    check_in_date = models.DateField()
    mood = models.CharField(max_length=50)
    notes = models.TextField(blank=True, null=True)

    def __str__(self):
        return f"Check-In for {self.user.user_name} on {self.check_in_date}"    
    
# Example model for Caloric and Macro Tracking
class CaloricIntake(models.Model):
    user = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    intake_date = models.DateField()
    calories = models.IntegerField()
    protein = models.FloatField()  # in grams
    carbs = models.FloatField()    # in grams
    fats = models.FloatField()     # in grams

    def __str__(self):
        return f"Caloric Intake for {self.user.user_name} on {self.intake_date}"
    