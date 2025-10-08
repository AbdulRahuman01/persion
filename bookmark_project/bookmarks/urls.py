from django.urls import path
from . import views

urlpatterns = [
    path('', views.welcome, name='welcome'),
    path('signup/', views.signup_view, name='signup'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('add/', views.add_bookmark, name='add_bookmark'),
    path('bookmarks/', views.bookmark_list, name='bookmark_list'),
    path('edit/', views.edit_bookmark, name='edit_bookmark'),
    path('delete/', views.delete_bookmark, name='delete_bookmark'),
]
