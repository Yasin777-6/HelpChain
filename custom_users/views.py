from django.shortcuts import render,get_object_or_404
from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, IsAuthenticatedOrReadOnly
from rest_framework.exceptions import ValidationError, PermissionDenied
from django.db.models import Q, Count, Avg, F
from django.utils import timezone
from datetime import timedelta
from .models import Volunteer,Departments,Task,Creator
from django.urls import reverse_lazy
from django.http import HttpResponseForbidden
from rest_framework_simplejwt.authentication import JWTAuthentication
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from django.contrib.auth.mixins import UserPassesTestMixin
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login
from rest_framework_simplejwt.tokens import RefreshToken
from django.http import HttpResponse
from django.contrib.auth import logout
from .forms import TaskForm
def logout_view(request):
    logout(request)
    response = redirect('login')
    response.delete_cookie('access_token')
    response.delete_cookie('refresh_token')
    return response
from django.utils.decorators import method_decorator
from django.views.decorators.csrf import csrf_exempt

@method_decorator(csrf_exempt, name='dispatch')
def loginView(request):
    if request.method=='POST':
        username = request.POST.get('username')
        password=request.POST.get('password')
        user = authenticate(request,username=username,password=password)
        if user:
            login(request,user)
            refresh=RefreshToken.for_user(user)
            if user.role=='creator':
             response=redirect('task_list')
             response.set_cookie('access_token',str(refresh.access_token))
             response.set_cookie('refresh_token',str(refresh))
            else:
                response=redirect('vtasklist')
                response.set_cookie('access_token',str(refresh.access_token))
                response.set_cookie('refresh_token',str(refresh))


            return response
        else:
            return render(request,'registration/login.html',{'error':'invalid credentials'})
    return render(request,'registration/login.html')
    

class JWTRequiredMixin:
    def dispatch(self,request,*args,**kwargs):
        auth=JWTAuthentication()
        token=request.COOKIES.get('access_token')
        if not token:
            HttpResponseForbidden('no acess token')
        
        validated_token=auth.get_validated_token(token)
        request.user=auth.get_user(validated_token)
        return super().dispatch(request,*args,**kwargs)
def volunteer_profile(request):
    user=request.user
    volunteer = get_object_or_404(Volunteer,user=user)
    return render(request,'volunteer/profile.html',{'profile':volunteer})

def assign_to_task(request, pk):
    user = request.user
    task = get_object_or_404(Task, id=pk)

    if request.user.is_authenticated:
        # ⚠️ Check your model: assigned_to is ForeignKey, not ManyToMany
        if task.assigned_to == user.volunteer:
            task.assigned_to = None
            task.is_assigned = False
        else:
            task.assigned_to = user.volunteer
            task.is_assigned = True
        task.save()

    return redirect('vtasklist')

class TaskListVolunt(ListView,JWTRequiredMixin,UserPassesTestMixin):
    model=Task
    template_name='volunteer/task_list.html'
    context_object_name='vtasks'
    paginate_by=15

class TaskDetailVolunteer(DetailView,JWTRequiredMixin,UserPassesTestMixin):
    model=Task
    template_name='volunteer/task_detail.html'
    context_object_name='vtask'





class TaskList(ListView,JWTRequiredMixin,UserPassesTestMixin):
    model=Task
    template_name='creator/task_list.html'
    context_object_name='ctasks'
    paginate_by=15


class TaskDetail(DetailView,JWTRequiredMixin,UserPassesTestMixin):
    model=Task
    template_name='creator/task_detail.html'
    context_object_name='ctask'


class TaskCreate(CreateView,JWTRequiredMixin,UserPassesTestMixin):
    model=Task
    form_class=TaskForm
    
    template_name='creator/create.html'
    
    success_url='/'
    def form_valid(self, form):
        form.instance.creator=self.request.user
        return super().form_valid(form)
    def test_func(self):
        return self.request.user.role=='creator'
class TaskDelete(DeleteView,JWTRequiredMixin):
    model=Task
    success_url=reverse_lazy('task_list')

    



