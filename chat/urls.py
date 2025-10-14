from django.urls import path

from . import views

urlpatterns = [
    path('', views.chat_list_user, name='chat_list'),
    path('users', views.user_list, name='user_list'),
    path('start/<int:user_id>/', views.start_chat, name='start_chat'),
    path('user/<int:user_id>/', views.chat_with_user, name='chat_with_user'),
]