from rest_framework import serializers
from .models import *

class Authorserializer(serializers.ModelSerializer):
    class Meta:
        model = AuthorModel
        fields='__all__'

class CategoryModelserializer(serializers.ModelSerializer):
    class Meta:
        model = CategoryModel
        fields='__all__'

class PostModelserializer(serializers.ModelSerializer):
    class Meta:
        model = PostModel
        fields='__all__'

class CommentModelserializer(serializers.ModelSerializer):
    class Meta:
        model = CommentModel
        fields='__all__'