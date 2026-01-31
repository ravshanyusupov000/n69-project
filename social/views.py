from datetime import timedelta

from django.utils.timezone import now
from rest_framework.viewsets import ModelViewSet
from rest_framework.views import APIView
from rest_framework.decorators import action
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response

from .models import Post, Comment, Like, Follow, Story, StoryView
from .serializers import PostSerializer, CommentSerializer, StorySerializer


class PostViewSet(ModelViewSet):
    serializer_class = PostSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Post.objects.all().order_by('-created_at')

    def get_serializer_context(self):
        ctx = super().get_serializer_context()
        ctx["request"] = self.request
        return ctx

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

    @action(detail=True, methods=['post'])
    def like(self, request, pk=None):
        post = self.get_object()
        like_qs = Like.objects.filter(post=post, user=request.user)

        if like_qs.exists():
            like_qs.delete()
            return Response({"liked": False})
        Like.objects.create(post=post, user=request.user)
        return Response({"liked": True})

    @action(detail=True, methods=['get', 'post'])
    def comments(self, request, pk=None):
        post = self.get_object()

        if request.method == 'GET':
            qs = post.comments.all().order_by('-created_at')
            ser = CommentSerializer(qs, many=True)
            return Response(ser.data)

        ser = CommentSerializer(data=request.data)
        ser.is_valid(raise_exception=True)
        ser.save(user=request.user, post=post)
        return Response(ser.data, status=201)


class CommentViewSet(ModelViewSet):
    serializer_class = CommentSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Comment.objects.filter(user=self.request.user).order_by('-created_at')


class FollowAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request, user_id):
        if request.user.id == user_id:
            return Response({"detail": "Ozingizni follow qila olmaysiz."}, status=400)

        Follow.objects.get_or_create(
            follower=request.user,
            following_id=user_id
        )
        return Response({"followed": True})

    def delete(self, request, user_id):
        Follow.objects.filter(
            follower=request.user,
            following_id=user_id
        ).delete()
        return Response({"followed": False})


class StoryViewSet(ModelViewSet):
    serializer_class = StorySerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Story.objects.filter(
            created_at__gte=now() - timedelta(hours=24)
        ).order_by('-created_at')

    def get_serializer_context(self):
        ctx = super().get_serializer_context()
        ctx["request"] = self.request
        return ctx

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

    @action(detail=True, methods=['post'])
    def view(self, request, pk=None):
        StoryView.objects.get_or_create(
            story_id=pk,
            user=request.user
        )
        return Response({"viewed": True})
