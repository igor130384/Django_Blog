from django.urls import path, include

from users.views import RegisterView, users_list

urlpatterns = [
    path('', include('django.contrib.auth.urls')),
    path('list/', users_list, name='users_list'),
    path('register/', RegisterView.as_view(), name='register'),








]