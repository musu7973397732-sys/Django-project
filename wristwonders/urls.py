"""
URL configuration for wristwonders project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include 
from wristwonders import views
from django.conf import settings
from django.conf.urls.static import static
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('Data_app.urls')),
    path('', views.homepage, name='home'),
    path('smart/', views.smartpage, name='smart'),
    path('analog/', views.analogpage, name='analog'),
    path('kids/', views.kidspage , name='kids'),
    path('login', views.loginpage , name='login'),
    path('logout', views.logout, name='logout'),
    path('logout/', auth_views.LogoutView.as_view(next_page='/'), name='logout'),
    path('mens/', views.menspage , name='mens'),
    path('womens', views.womenspage, name='womens'),
    path('sign-up', views.signuppage, name='sign-up'),
    path('query', views.querypage, name='query'),
    path('detailpage/<int:pk>/', views.detailpage,name='detailpage'),
    path('add_to_cart', views.add_to_cart,name='add_to_cart'),
    path('cart', views.cart,name='cart'),
    path('plus_cart/', views.plus_cart, name='plus_cart'),
    path('minus_cart/', views.minus_cart, name='minus_cart'),
    path('remove_cart/', views.remove_cart, name='remove_cart'),
    path('checkout/', views.checkout, name='checkout'),
    
  
    
]+ static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)


