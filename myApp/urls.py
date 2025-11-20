from . import views 
from django.urls import path, include
from django.contrib.auth import views as auth_views
from .views import login_view
from .views import details_view
from django.contrib.auth.views import LogoutView
from .views import custom_pc
from .views import forgot_password
from .views import checkout

urlpatterns = [
   
    path('', views.index, name='index'),
    path('shop/', views.shop, name='shop'),
    path('register/', views.register_view, name='register'),
    path('login/', login_view, name='login'),
    path('cart/', views.cart, name='cart'),
    path('login/', views.login_view, name='login'),
    path('details/', details_view, name='details'),
    path('category/<int:category_id>/', views.category_detail, name='category_detail'),
    path('forgot-password/', forgot_password, name='forgot_password'),
    path('checkout/', checkout, name='checkout'),
    path('admin_dashboard/', views.admin_dashboard, name='admin_dashboard'),
    path('logout/', views.logout_view, name='logout'),
    path('add_product/', views.add_product, name='add_product'),
    path('product-list/', views.product_list, name='product_list'),
    path('edit-product/<int:product_id>/', views.edit_product, name='edit_product'),
    path('delete-product/<int:product_id>/', views.delete_product, name='delete_product'),
    path('user-list/', views.user_list, name='user_list'),
    path('delete-user/<int:user_id>/', views.delete_user, name='delete_user'), 
    path('my-account/', views.my_account, name='my_account'),
    path('edit-account/', views.edit_account, name='edit_account'),
    path('change-password/', views.change_password, name='change_password'),
    path('user_product_list/', views.user_product_list, name='user_product_list'),  
    path('product/<int:product_id>/', views.product_detail, name='product_detail'),
    path('add_to_cart/<int:product_id>/', views.add_to_cart, name='add_to_cart'),
    path('user_cart/', views.user_cart, name='cart'),
    path('checkout/', views.checkout, name='checkout'),
    path('payment-success/', views.payment_success, name='payment_success'),
    path('view-orders/', views.view_orders, name='view_orders'),
    path('order-detail/<int:order_id>/', views.order_detail, name='order_detail'),
    path('manage_orders/', views.manage_orders, name='manage_orders'),
    path('approve-order/<int:order_id>/', views.approve_order, name='approve_order'),
    path('my-orders/', views.my_orders, name='my_orders'),  # URL for the 'my_orders' page
    path('custom-pc/', custom_pc, name='custom_pc'),
    path('category/<str:category_id>/', views.category_detail, name='category_detail'),
    path('update-cart-item/<int:product_id>/', views.update_cart_item_quantity, name='update_cart_item_quantity'),
    path('remove-from-cart/<int:item_id>/', views.remove_cart_item, name='remove_cart_item'),



]