from django.urls import path
from .views import loginView,TaskCreate,TaskDetail,TaskList,TaskDelete,assign_to_task,TaskDetailVolunteer,TaskListVolunt

urlpatterns = [
    path('',TaskList.as_view(),name='task_list'),
    path('tasks/<int:pk>/',TaskDetail.as_view(), name='task_detail'),
    path('create/',TaskCreate.as_view(),name='task_create'),
    path('<int:pk>/delete/',TaskDelete.as_view(),name='task_delete'),
    path('login/',loginView,name='login'),
    path('<int:pk>/assign/',assign_to_task,name='assign'),
    path('<int:pk>/task/',TaskDetailVolunteer.as_view(),name='vtask_detail'),
    path('tasks',TaskListVolunt.as_view(),name='vtasklist'),
]
