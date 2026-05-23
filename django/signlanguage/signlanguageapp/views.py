from django.http import HttpResponse
from django.shortcuts import redirect, render
from django.views import View

from signlanguageapp.forms import ComplaintForm, FeedBackForm, RatingForm, UserForm
from signlanguageapp.models import *


# Create your views here.

class LoginView(View):
    def get(self, request):
        return render(request,'adminstration/login.html')
    def post(self, request):
        Username =request.POST['Username']
        Password =request.POST['Password']
       
        try:
            obj = LoginTable.objects.get(Username=Username, Password=Password)
            request.session['user_id'] = obj.id

            # Handle based on user type
            if obj.UserType == 'admin':
                return HttpResponse('''<script>alert("Welcome back");window.location='dashboard'</script>''')
            elif obj.UserType == 'user':
                return HttpResponse('''<script>alert("Welcome back");window.location='user_dashboard'</script>''')       
            else:
                return HttpResponse('''<script>alert("User not found");window.location='login'</script>''')

        except LoginTable.DoesNotExist:
            # Handle case where login details do not exist
            return HttpResponse('''<script>alert("Invalid username or password"); window.location='/'</script>''')
    

# ////////////////////////////////////// ADMIN  ///////////////////////////////////////////////////////
class DashBoard(View):
    def get(self, request):
        return render(request,'adminstration/dashboard.html')    
    
class ViewUser(View):
    def get(self, request):
        obj = UserTable.objects.all()
        return render(request,'adminstration/viewuser.html', {'val': obj})
    
class ViewFeedBack(View):
    def get(self, request):
        obj =feedbackTable.objects.all()
        return render(request,'adminstration/feedback.html', {'val': obj})

    
class ViewRating(View):
    def get(self, request):
        obj =RatingTable.objects.all()
        print(obj)
        return render(request,'adminstration/rating.html', {'val': obj,'Rating':obj})

class ViewComplaint(View):
    def get(self, request):
        obj =ComplaintTable.objects.all()
        return render(request,'adminstration/complaint.html',{'val': obj})
    
class submitresponse(View):
    def post(self,request,id):
        complaint=ComplaintTable.objects.get(id=id)
        replay_test=request.POST.get('response')
        complaint.Reply=replay_test
        complaint.save()
        return HttpResponse('''<script>alert("Replays end succesfully"); window.location='/Viewcomplaint'</script>''')
    

    
#////////////////////////////////// USER //////////////////////////////////////////////////////

class Register(View):
    def get(self,request):
        return render(request,'user/register.html')
    def post(self,request):
        form = UserForm(request.POST)
        if form.is_valid():
            f=form.save(commit=False)
            f.LOGINID=LoginTable.objects.create(
                Username=request.POST['username'],
                Password=request.POST['Password'],
                UserType='user'
            )
            f.save()
            return HttpResponse('''<script>alert("success");window.location='/user_dashboard'</script>''')  
         
class viewfeedbacks(View):
    def get(self,request):
        id = request.session['user_id']
        obj = feedbackTable.objects.filter(UserID__LoginId__id=id)

        return render(request,'user/viewfeedbacks.html',{'val': obj}) 
class Addnewfeedback(View):
    def get(self,request):
        return render(request,'user/feedback.html') 
    def post(self,request):
        c =UserTable.objects.get(LoginId__id=request.session['user_id'])
        form = FeedBackForm(request.POST)
        if form.is_valid():
            reg=form.save(commit=False)
            reg.UserID = c
            reg.save()
            return HttpResponse('''<script>alert("success");window.location='/viewfeedbacks'</script>''')   


class  SendFeedBack(View):
    def get(self,request):
        return render(request,'user/feedback.html') 
      
            
class Sendcomplaint(View):
    def get(self,request):
        id = request.session['user_id']
        print(id,'user id ')
        obj = ComplaintTable.objects.filter(UserID__LoginId__id=id)
        print(obj,'*******************************')
        return render(request,'user/complaintdetails.html',{'val': obj})    
class Addnewcomplaint(View):
    def get(self,request):
        return render(request,'user/complain.html')  
    def post(self,request):
        c =UserTable.objects.get(LoginId__id=request.session['user_id'])
        form = ComplaintForm(request.POST)
        if form.is_valid():
            reg=form.save(commit=False)
            reg.UserID = c
            reg.save()
            return HttpResponse('''<script>alert("success");window.location='/Sendcomplaint'</script>''')   
    


 

class SendRating(View):
    def get(self,request):
        return render(request,'user/rating.html')  
    def post(self,request):
        c =UserTable.objects.get(LoginId__id=request.session['user_id'])
        form = RatingForm (request.POST)
        if form.is_valid():
            reg=form.save(commit=False)
            reg.UserID = c
            reg.save()
            return HttpResponse('''<script>alert("success");window.location='/Sendrating'</script>''')   

class UserDashboard(View):
    def get(self, request):
        return render(request,'user/user_dashboard.html')

from real_time_detection import detection
class detections(View):
    def get(self,request):
        detection()    
        return redirect('userdash')
 
from django.shortcuts import render
from django.http import StreamingHttpResponse
from camera import generate_frames

class isl_page(View):
    def get(self,request):
        return render(request, 'user/isl_live.html')

class video_feed(View):
    def get(self,request):
        return StreamingHttpResponse(
            generate_frames(),
            content_type='multipart/x-mixed-replace; boundary=frame'
        )
 


import subprocess
from django.http import JsonResponse

from django.http import HttpResponseRedirect, JsonResponse
from django.views import View
import subprocess
import socket
import time

class StartSignAnimationView(View):
    def get(self, request):
        print("Starting sign animation frontend...")

        project_path = r"C:\Users\USER\Desktop\django\signlanguage\sign_animation"
        frontend_url = "http://localhost:4200/"

        try:
            # Step 1: Check if frontend already running
            if self.is_port_in_use(4200):
                print("Frontend already running.")
                return HttpResponseRedirect(frontend_url)

            # Step 2: Start frontend in background
            subprocess.Popen(
                "npm start",
                cwd=project_path,
                shell=True
            )

            # Step 3: Wait for the server to come up (max 45 sec)
            print("Waiting for Angular server to start...")
            for i in range(45):
                if self.is_port_in_use(4200):
                    print("Angular server is up!")
                    return HttpResponseRedirect(frontend_url)
                time.sleep(1)

            # Step 4: Timeout
            print("Timeout: Angular did not start in time.")
            return JsonResponse({
                "status": "starting",
                "message": "Frontend is starting... Try refreshing after a few seconds."
            })

        except Exception as e:
            print("Error starting frontend:", e)
            return JsonResponse({"status": "error", "message": str(e)})

    @staticmethod
    def is_port_in_use(port):
        """Check if a given TCP port is in use (localhost)."""
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            return s.connect_ex(("localhost", port)) == 0