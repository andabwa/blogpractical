from django.urls import path
from .views import *

urlpatterns=[ 

    path('',Home,name='home'),
    path('create/',createPost.as_view(),name='create'),
    path('post',listPost.as_view(),name='list_Post'),
    path('post/<int:pk>/detail',postDetail.as_view(),name='post_detail'),
    path('post/<int:pk>update',updatepost.as_view(),'name=update_post'),
    path('post/<int:pk>/delete',deletePost.as_view(),name='delete_post')
        
]