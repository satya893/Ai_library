from django.urls import path
# URL Configuration for Nata app
from . import views

urlpatterns = [
    path('', views.landing_page, name='landing'),
    path('dashboard/', views.home, name='home'),
    path('login/', views.login_view, name='login'),
    path('register/', views.register_view, name='register'),
    path('logout/', views.logout_view, name='logout'),
    path('toggle_bookmark/<int:tool_id>/', views.toggle_bookmark, name='toggle_bookmark'),
    path('my-library/', views.my_library, name='my_library'),
    path('random/', views.random_tool, name='random_tool'),
]
# Force reload
