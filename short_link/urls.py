from django.urls import path
from . import views

urlpatterns = [
    path('create_link/', views.create_link, name='create_link'),
    path('shorten_link/', views.shorten_link, name='shorten_link'),
    path('shortlink/<unique_id>/', views.send_location, name='send_location'),
]
