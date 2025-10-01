from django.urls import path

from . import views
from .views import PostUpdateView, PostCreateView, PostEditView, PostDeleteView

urlpatterns = [
    path('', views.post_list, name='post_list'),
    path('user/', views.post_list_user, name='post_list_user'),
    path('create/', PostCreateView.as_view(), name='create_post'),
    path('<int:pk>/update/', PostUpdateView.as_view(), name='update_post'),
    path('<int:pk>/edite/', PostEditView.as_view(), name='post'),
    path('<int:pk>/delete/', PostDeleteView.as_view(), name='post_delete'),
]