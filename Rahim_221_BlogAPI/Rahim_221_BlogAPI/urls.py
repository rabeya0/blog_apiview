
from django.contrib import admin
from django.urls import path
from blog_app.views import *

urlpatterns = [
    path('admin/', admin.site.urls),
    path('catagory_list/', catagory_list, name='catagory_list'),
    path('catagory_detail/<int:pk>/', catagory_detail, name='catagory_detail'),
    
    path('PostModel_list/', PostModel_list, name='PostModel_list'),
    path('PostModel_detail/<int:pk>/', PostModel_detail, name='PostModel_detail'),
    
    path('CommentModel_list/', CommentModel_list, name='CommentModel_list'),
    path('CommentModel_detail/<int:pk>/', CommentModel_detail, name='CommentModel_detail'),
]
