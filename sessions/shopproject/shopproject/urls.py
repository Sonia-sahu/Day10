from django.contrib import admin 

from django.urls import path 

from shopapp import views 

 

urlpatterns = [ 

    path('admin/', admin.site.urls), 

    path('login/', views.login_view, name='login'), 

    path('logout/', views.logout_view, name='logout'), 

    path('products/', views.product_list, name='products'), 

    path('products/<int:id>/', views.product_detail, name='product_detail'), 

    path('products/add/', views.product_add, name='product_add'), 

    path('products/edit/<int:id>/', views.product_edit, name='product_edit'), 

    path('products/delete/<int:id>/', views.product_delete, name='product_delete'), 

] 