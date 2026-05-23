
from django.urls import path

from .views import *

urlpatterns = [
#/////////ADMINISTRATION  //////////////////////////////////////////  
    path('',LoginView.as_view(),name='login'),
    path('dashboard',DashBoard.as_view(),name='dashboard'),
    path('viewuser',ViewUser.as_view(),name='viewuser'),
    path('Viewfeedback',ViewFeedBack.as_view(),name='ViewFeedBack'),
    path('Viewrating',ViewRating.as_view(),name='rating'),
    path('Viewcomplaint',ViewComplaint.as_view(),name='Viewcomplaint'),
    path('submitresponse/<int:id>/', submitresponse.as_view(), name='submitresponse'),


#//////////USER ////////////////////////////////////////
    path('register',Register.as_view(),name='register'),
    path('viewfeedbacks',viewfeedbacks.as_view(),name='viewfeedbacks'),
    path('Addnewfeedback',Addnewfeedback.as_view(),name='Addnewfeedback'),
    path('Sendfeedback',SendFeedBack.as_view(),name='feedback'),
    path('Sendcomplaint',Sendcomplaint.as_view(),name='Sendcomplaint'),
    path('Addnewcomplaint',Addnewcomplaint.as_view(),name='Addnewcomplaint'),
    path('Sendrating',SendRating.as_view(),name='rating'),    
    path('user_dashboard',UserDashboard.as_view(),name='user_dashboard'),
    path('isl/', isl_page.as_view(), name='isl_page'),
    path('video_feed/', video_feed.as_view(), name='video_feed'),
    path('detections',detections.as_view(),name='detections'),
    path('sign_animation',StartSignAnimationView.as_view(),name='sign_animation'),   
]