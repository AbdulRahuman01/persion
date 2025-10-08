from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .forms import SignUpForm, BookmarkForm
from .models import Bookmark
from django.core.paginator import Paginator
from django.db.models import Q

def signup_view(request):
    if request.method == 'POST':
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('bookmark_list')
    else:
        form = SignUpForm()
    return render(request, 'bookmarks/signup.html', {'form': form})

from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth import login as auth_login

def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            auth_login(request, form.get_user())
            return redirect('bookmark_list')
    else:
        form = AuthenticationForm()
    return render(request, 'bookmarks/login.html', {'form': form})

@login_required
def add_bookmark(request):
    if request.method == 'POST':
        form = BookmarkForm(request.POST)
        if form.is_valid():
            # enforce max 5 bookmarks per user
            if request.user.bookmarks.count() >= 5:
                form.add_error(None, "You can only add up to 5 bookmarks.")
            else:
                bm = form.save(commit=False)
                bm.user = request.user
                bm.save()
                messages.success(request, "Bookmark added.")
                return redirect('bookmark_list')
    else:
        form = BookmarkForm()
    return render(request, 'bookmarks/add.html', {'form': form})

@login_required
def bookmark_list(request):
    q = request.GET.get('q', '')
    qs = Bookmark.objects.filter(user=request.user)
    if q:
        qs = qs.filter(Q(title__icontains=q) | Q(url__icontains=q))
    paginator = Paginator(qs, 5)  # show 5 per page
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    return render(request, 'bookmarks/list.html', {'page_obj': page_obj, 'q': q})
