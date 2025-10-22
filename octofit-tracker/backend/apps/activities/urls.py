from django.urls import path
from . import views

urlpatterns = [
    path('', views.ActivityListView.as_view(), name='activity-list'),
    path('<int:pk>/', views.ActivityDetailView.as_view(), name='activity-detail'),
    path('create/', views.ActivityCreateView.as_view(), name='activity-create'),
    path('update/<int:pk>/', views.ActivityUpdateView.as_view(), name='activity-update'),
    path('delete/<int:pk>/', views.ActivityDeleteView.as_view(), name='activity-delete'),
]