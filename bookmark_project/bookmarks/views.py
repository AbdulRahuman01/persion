from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.core.paginator import Paginator
from django.db.models import Q
from .forms import SignUpForm, BookmarkForm
from .models import Bookmark

def welcome(request):
    return render(request, 'bookmarks/welcome.html')

def signup_view(request):
    if request.method == 'POST':
        form = SignUpForm(request.POST)
        if form.is_valid():
            form.save()  
            messages.success(request, 'Account created successfully! Please login.')
            return redirect('welcome')  
    else:
        form = SignUpForm()
    return render(request, 'bookmarks/signup.html', {'form': form})


def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            login(request, form.get_user())
            return redirect('bookmark_list')
        else:
            messages.error(request, 'Invalid username or password')
    else:
        form = AuthenticationForm()
    return render(request, 'bookmarks/login.html', {'form': form})

@login_required(login_url='login')
def logout_view(request):
    logout(request)
    return redirect('welcome')

@login_required(login_url='login')
def add_bookmark(request):
    if Bookmark.objects.filter(user=request.user).count() >= 5:
        return render(request, 'bookmarks/error.html', {'message': 'You can only add 5 bookmarks.'})
    
    if request.method == 'POST':
        form = BookmarkForm(request.POST)
        if form.is_valid():
            bookmark = form.save(commit=False)
            bookmark.user = request.user
            bookmark.save()
            return redirect('bookmark_list')
    else:
        form = BookmarkForm()
    return render(request, 'bookmarks/add_bookmark.html', {'form': form})

@login_required(login_url='login')
def bookmark_list(request):
    query = request.GET.get('q', '')
    bookmarks = Bookmark.objects.filter(user=request.user).filter(
        Q(title__icontains=query) | Q(url__icontains=query)
    ).order_by('-added_at')
    
    paginator = Paginator(bookmarks, 3)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    return render(request, 'bookmarks/bookmark_list.html', {'page_obj': page_obj, 'query': query})

@login_required(login_url='login')
def edit_bookmark(request, bookmark_id):
    bookmark = get_object_or_404(Bookmark, id=bookmark_id, user=request.user)
    if request.method == 'POST':
        form = BookmarkForm(request.POST, instance=bookmark)
        if form.is_valid():
            form.save()
            return redirect('bookmark_list')
    else:
        form = BookmarkForm(instance=bookmark)
    return render(request, 'bookmarks/edit_bookmark.html', {'form': form})

@login_required(login_url='login')
def delete_bookmark(request, bookmark_id):
    bookmark = get_object_or_404(Bookmark, id=bookmark_id, user=request.user)
    if request.method == 'POST':
        bookmark.delete()
        return redirect('bookmark_list')
    return render(request, 'bookmarks/delete_bookmark.html', {'bookmark': bookmark})
