from django.urls import path
from .views import PostListCreateAPIView
from .views import PostRetrieveUpdateDeleteAPIView
from .views import RegisterAPIView
from .views import LoginAPIView

urlpatterns = [
    path('all/', PostListCreateAPIView.as_view(), name='blog-list-create'),
    path('posts/<int:pk>/', PostRetrieveUpdateDeleteAPIView.as_view(), name='post-detail'),
    path('register/', RegisterAPIView.as_view(), name='register'),
    path('login/', LoginAPIView.as_view(), name='login'),
]