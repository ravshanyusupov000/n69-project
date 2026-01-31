from rest_framework import serializers
from .models import Post, Comment, Story
from users.models import User


class UserShortSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ('id', 'username')


class CommentSerializer(serializers.ModelSerializer):
    user = UserShortSerializer(read_only=True)

    class Meta:
        model = Comment
        fields = ('id', 'text', 'user', 'created_at')


class PostSerializer(serializers.ModelSerializer):
    user = UserShortSerializer(read_only=True)
    likes_count = serializers.SerializerMethodField()
    comments_count = serializers.SerializerMethodField()
    is_liked = serializers.SerializerMethodField()

    class Meta:
        model = Post
        fields = (
            'id', 'user', 'title', 'desc', 'file',
            'likes_count', 'comments_count', 'is_liked',
            'created_at'
        )

    def get_likes_count(self, obj):
        return obj.likes.count()

    def get_comments_count(self, obj):
        return obj.comments.count()

    def get_is_liked(self, obj):
        user = self.context['request'].user
        if user.is_anonymous:
            return False
        return obj.likes.filter(user=user).exists()


class StorySerializer(serializers.ModelSerializer):
    user = UserShortSerializer(read_only=True)
    views_count = serializers.SerializerMethodField()

    class Meta:
        model = Story
        fields = ('id', 'user', 'file', 'views_count', 'created_at')

    def get_views_count(self, obj):
        return obj.views.count()
