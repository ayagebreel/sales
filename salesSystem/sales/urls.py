from django.urls import path
from . import views

urlpatterns = [

    #Employee
    path('', views.employee_list, name='employee_list'),
    path('employees/', views.employee_list, name='employee_list'),
    path('employees/add/', views.employee_create, name='employee_add'),
    path('employees/update/<int:id>/', views.employee_update, name='employee_update'),
    path('employees/delete/<int:id>/', views.employee_delete, name='employee_delete'),

    # Client
    path('clients/', views.client_list, name='client_list'),
    path('clients/add/', views.client_create, name='client_add'),
    path('clients/update/<int:id>/', views.client_update, name='client_update'),
    path('clients/delete/<int:id>/', views.client_delete, name='client_delete'),

    # Product
    path('products/', views.product_list, name='product_list'),
    path('products/add/', views.product_create, name='product_add'),
    path('products/update/<int:id>/', views.product_update, name='product_update'),
    path('products/delete/<int:id>/', views.product_delete, name='product_delete'),

    # Sale
    path('sales/add/', views.sale_create, name='sale_add'),

    # Report
    path('report/', views.sales_report, name='sales_report'),
]