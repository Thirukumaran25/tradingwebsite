# In your urls.py
from django.urls import path
from . import views

urlpatterns = [
    path('blog/', views.blog, name='blog'),
    path('blog/<str:content_type>/', views.blog, name='blog_content'),
    path('about', views.about, name='about'),
    path('', views.home, name='home'),
    path('partner', views.partner, name='partner'),
    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
]