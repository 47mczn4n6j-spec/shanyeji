from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from .models import Product, Post, ContactMessage


def home(request):
    featured = Product.objects.filter(is_featured=True)[:6]
    latest_posts = Post.objects.all()[:6]
    return render(request, 'core/home.html', {
        'featured': featured,
        'latest_posts': latest_posts,
    })


def product_list(request):
    products = Product.objects.all()
    return render(request, 'core/product_list.html', {'products': products})


def product_detail(request, slug):
    product = get_object_or_404(Product, slug=slug)
    return render(request, 'core/product_detail.html', {'product': product})


def cart(request):
    return render(request, 'core/cart.html')


def about(request):
    return render(request, 'core/about.html')


def post_list(request):
    posts = Post.objects.all()
    return render(request, 'core/post_list.html', {'posts': posts})


def post_detail(request, slug):
    post = get_object_or_404(Post, slug=slug)
    return render(request, 'core/post_detail.html', {'post': post})


def contact(request):
    if request.method == 'POST':
        name = request.POST.get('name', '').strip()
        email = request.POST.get('email', '').strip()
        message = request.POST.get('message', '').strip()
        if name and email and message:
            ContactMessage.objects.create(name=name, email=email, message=message)
            messages.success(request, '提交成功，我们会尽快联系你。')
        else:
            messages.error(request, '请填写完整信息。')
    return redirect(request.META.get('HTTP_REFERER', 'home'))