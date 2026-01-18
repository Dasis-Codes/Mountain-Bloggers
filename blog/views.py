from django.shortcuts import render, HttpResponse
from django.core.paginator import Paginator
from blog.models import Blog, Contact

# Create your views here.
def home(request):
    return render(request, 'index.html')

def blog(request):
    blog_list = Blog.objects.all().order_by('-time')  # optional ordering
    paginator = Paginator(blog_list, 5)  # 5 blogs per page

    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    return render(request, 'blog.html', {
        'page_obj': page_obj
    })

def contact(request):
    if request.method=="POST":
        name=request.POST['name']
        email=request.POST['email']
        phone=request.POST['phone']
        desc=request.POST['desc']
        contact = Contact(name=name, email=email, phone=phone, desc=desc)
        contact.save()
        print('the data has been saved to db')

    return render(request, 'contact.html')

def search(request):
    return render(request, 'search.html')

def blogpost(request, slug):
    blog = Blog.objects.filter(slug=slug).first()
    return render(request,'blogpost.html', {'blog': blog})