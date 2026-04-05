from django.urls import path, include
from . import views
from rest_framework.routers import DefaultRouter

router = DefaultRouter()
router.register(r'tasks', views.TaskViewSet, basename='task')

urlpatterns = [
    path('', views.task_list),
    path('create/', views.create_task),
    path('<int:pk>/edit/', views.update_task),
    path('<int:pk>/delete/', views.delete_task),
    path('register/', views.register),
    path('api/', include(router.urls)),
]