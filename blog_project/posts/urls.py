from django.urls import path
from .views import post_list, post_detail, create_post, update_post, delete_post

urlpatterns = [
    path('', post_list, name='post_list'),
    path('<int:pk>/', post_detail, name='post_detail'),
    path('create_post/', create_post, name='create_post'),
    path('<int:pk>/edit/', update_post, name='update_post'),
    path('<int:pk>/delete/', delete_post, name='delete_post'),
]