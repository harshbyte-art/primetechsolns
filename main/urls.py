from django.urls import path
from .views import home, register_view, login_view, logout_view
from main import views

urlpatterns = [
    path('', home, name='home'),
    path('register/', register_view, name='register'),
    path('login/', login_view, name='login'),
    path('logout/', logout_view, name='logout'),
    path('contact/', views.contact_dashboard, name='contact_dashboard'),
]
