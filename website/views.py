from django.shortcuts import render

# Create your views here.
def index(request):
    return render(request,'website/index.html',{})


def demo(request):
    return render(request,'website/demo.html',{})

def archives(request):
    return render(request,'website/archives.html',{})

def pages(request):
    return render(request,'website/pages.html',{})

def single(request):
    return render(request,'website/single.html',{})

def blog(request):
    return render(request,'website/blog.html',{})