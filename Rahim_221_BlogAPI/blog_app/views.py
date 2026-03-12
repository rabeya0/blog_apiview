from django.shortcuts import render,redirect
from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import *
from .serializer import *

@api_view(["GET", "POST"])
def catagory_list(request):
    if request.method == "GET":
        snippets = CategoryModel.objects.all()
        serializer = CategoryModelserializer(snippets, many=True)
        return Response(serializer.data)

    elif request.method == "POST":
        serializer = CategoryModelserializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    
    
@api_view(["GET", "PUT", "DELETE"])
def catagory_detail(request, pk):
    try:
        snippet = CategoryModel.objects.get(pk=pk)
    except CategoryModel.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND)

    if request.method == "GET":
        serializer = CategoryModelserializer(snippet)
        return Response(serializer.data)

    elif request.method == "PUT":
        serializer = CategoryModelserializer(snippet, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    elif request.method == "DELETE":
        snippet.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)    

@api_view(["GET", "POST"])
def PostModel_list(request):
    if request.method == "GET":
        snippets = PostModel.objects.all()
        serializer = PostModelserializer(snippets, many=True)
        return Response(serializer.data)

    elif request.method == "POST":
        serializer = PostModelserializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    
    
@api_view(["GET", "PUT", "DELETE"])
def PostModel_detail(request, pk):
    try:
        snippet = PostModel.objects.get(pk=pk)
    except PostModel.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND)

    if request.method == "GET":
        serializer = PostModelserializer(snippet)
        return Response(serializer.data)

    elif request.method == "PUT":
        serializer = PostModelserializer(snippet, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    elif request.method == "DELETE":
        snippet.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)    
    

@api_view(["GET", "POST"])
def CommentModel_list(request):
    if request.method == "GET":
        snippets = CommentModel.objects.all()
        serializer = CommentModelserializer(snippets, many=True)
        return Response(serializer.data)

    elif request.method == "POST":
        serializer = CommentModelserializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    
    
@api_view(["GET", "PUT", "DELETE"])
def CommentModel_detail(request, pk):
    try:
        snippet = CommentModel.objects.get(pk=pk)
    except CommentModel.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND)

    if request.method == "GET":
        serializer = CommentModelserializer(snippet)
        return Response(serializer.data)

    elif request.method == "PUT":
        serializer = CommentModelserializer(snippet, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    elif request.method == "DELETE":
        snippet.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)    
    
    
    

    