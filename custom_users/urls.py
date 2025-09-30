from django.urls import path
from .views import loginView,TaskCreate,TaskDetail,TaskList,TaskDelete

urlpatterns = [
    path('',TaskList.as_view(),name='task_list'),
    path('tasks/<int:pk>/',TaskDetail.as_view(), name='task_detail'),
    path('create/',TaskCreate.as_view(),name='task_create'),
    path('<int:pk>/delete/',TaskDelete.as_view(),name='task_delete'),
    path('login/',loginView,name='login')

]
