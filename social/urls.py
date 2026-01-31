from django.urls import path
from rest_framework.routers import DefaultRouter
from .views import PostViewSet, CommentViewSet, StoryViewSet, FollowAPIView

router = DefaultRouter()
router.register(r'posts', PostViewSet, basename='posts')
router.register(r'comments', CommentViewSet, basename='comments')
router.register(r'stories', StoryViewSet, basename='stories')

urlpatterns = [
    path('users/<int:user_id>/follow/', FollowAPIView.as_view()),
]

urlpatterns += router.urls
