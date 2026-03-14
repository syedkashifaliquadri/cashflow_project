from django.urls import path
from . import views

urlpatterns = [
    path('', views.upload_view, name="upload"),
    path('process/<int:pk>/', views.process_view, name="process"),
    path('history/', views.history_view, name="history"),
]
