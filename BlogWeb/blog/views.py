from django.shortcuts import render
from .models import *
from django.views.generic import CreateView,DetailView,DeleteView,UpdateView,ListView
from django.urls import reverse_lazy


def Home(request):
    return render(request,'blog/index.html')

# Create your views here.
class createPost(CreateView):
    model=blogPost
    fields=['title','content']
    template_name='blog/create_post.html'
    success_url=reverse_lazy('home')

class listPost(ListView):
    model=blogPost
    context_object_name='posts'
    template_name='blog/listpost.html'
    #detailviews
class postDetail(DetailView):
    model=blogPost
    template_name='blog/Post_detail.html'
    context_object_name='pt'
    #updateviews
class updatepost(DetailView):
    models=blogPost
    template_name='blog/delete_post.html'
    success_url=reverse_lazy('list_Post')
    #deleteviews
class deletePost(DeleteView):
            
    model=blogPost
    tempalte_name='blog/delete_post.html'
    context_object_name='del'
    success_url=reverse_lazy('list_post')


