from django.urls import path
from .views import home
from .views import detail_products, product_list, product_detail, product_create, product_update, product_delete, index, detail, add_product_to_cart, cart_detail, increment_quantity, decrement_quantity, update_quantity, delete_product, confirm
from .views import display_order, update_order_status


urlpatterns=[
    path('home', home, name='home'),
    path('index', index, name='index'),
    path('detail', detail, name='detail'),
    path('detail_products/<int:product_id>/', detail_products, name='detail_products'),

    #cart paths
    path('add_to_cart/<int:product_id>/', add_product_to_cart, name='add_product_to_cart'),
    path('cart/', cart_detail, name='cart'),
    path('confirm_order/<int:product_id>/', home, name='confirm_order'),
    path('increment_quantity/<int:product_id>/', increment_quantity, name='increment_quantity'),
    path('decrement_quantity/<int:product_id>/', decrement_quantity, name='decrement_quantity'),
    path('update_quantity/<int:product_id>/', update_quantity, name='update_quantity'),
    path('delete_product/<int:product_id>/', delete_product, name='delete_product'),
    path('confirm/', confirm, name='confirm'),

    ###################
    # path('top_products/', top_products, name='top_products'),
    ###########

    #delivery guy paths
    path('display_order/', display_order, name='display_order'),
        path('update_order_status/<int:order_id>/<str:new_status>/', update_order_status, name='update_order_status'),

    

    #product paths
    path('products/', product_list, name='product_list'),
    path('products/<int:pk>/', product_detail, name='product_detail'),
    path('products/new/', product_create, name='product_create'),
    path('products/<int:pk>/edit/', product_update, name='product_update'),
    path('products/<int:pk>/delete/', product_delete, name='product_delete'),
]