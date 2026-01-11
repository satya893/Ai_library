from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, authenticate
from django.contrib.auth.models import User
from django.contrib import messages
from django.http import JsonResponse
from django.contrib.auth.decorators import login_required
from .models import Tool, Bookmark
import random

def get_categorized_tools(tools):
    categories = {}
    for tool in tools:
        cat = tool.category
        if cat not in categories:
            categories[cat] = []
        categories[cat].append(tool)
    return categories

def landing_page(request):
    return render(request, 'Nata/home1.html')

def home(request):
    tools = Tool.objects.all()
    
    # Annotate with is_bookmarked for the current user
    if request.user.is_authenticated:
        bookmarked_ids = set(Bookmark.objects.filter(user=request.user).values_list('tool_id', flat=True))
        for tool in tools:
            tool.is_bookmarked = tool.id in bookmarked_ids
    
    categories = get_categorized_tools(tools)
    return render(request, 'Nata/home.html', {'categories': categories})

@login_required
def toggle_bookmark(request, tool_id):
    if request.method == 'POST':
        tool = get_object_or_404(Tool, id=tool_id)
        bookmark, created = Bookmark.objects.get_or_create(user=request.user, tool=tool)
        
        if not created:
            bookmark.delete()
            is_bookmarked = False
        else:
            is_bookmarked = True
            
        return JsonResponse({'is_bookmarked': is_bookmarked})
    return JsonResponse({'error': 'Invalid request'}, status=400)

@login_required
def my_library(request):
    bookmarks = Bookmark.objects.filter(user=request.user).select_related('tool')
    tools = [b.tool for b in bookmarks]
    
    # Mark all as bookmarked (since they are in library)
    for tool in tools:
        tool.is_bookmarked = True
        
    categories = get_categorized_tools(tools)
    return render(request, 'Nata/home.html', {'categories': categories, 'library_mode': True})

def random_tool(request):
    tools = list(Tool.objects.all())
    if tools:
        tool = random.choice(tools)
        return redirect(tool.url)
    return redirect('home')

def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('home')
        else:
            messages.error(request, 'Invalid username or password.')
    return render(request, 'Nata/login.html')

def register_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')

        if password != confirm_password:
            messages.error(request, 'Passwords do not match.')
            return render(request, 'Nata/register.html')
        
        if User.objects.filter(username=username).exists():
            messages.error(request, 'Username already taken.')
            return render(request, 'Nata/register.html')

        user = User.objects.create_user(username=username, email=email, password=password)
        login(request, user)
        return redirect('home')

    return render(request, 'Nata/register.html')

def logout_view(request):
    from django.contrib.auth import logout
    logout(request)
    return redirect('landing')

