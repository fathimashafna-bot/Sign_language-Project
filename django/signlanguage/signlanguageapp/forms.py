from django.forms import ModelForm

from signlanguageapp.models import *


class UserForm(ModelForm):
    class Meta:
        model=UserTable
        fields=['Name','PhoneNumber','Place','Email','dateofbirth']

class ComplaintForm(ModelForm):
    class Meta:
        model=ComplaintTable
        fields=['Complaint']
        
class FeedBackForm(ModelForm):
    class Meta:
        model=feedbackTable
        fields=['Feedback']

class RatingForm(ModelForm):
    class Meta:
        model=RatingTable
        fields=['Rating','UserID']        

