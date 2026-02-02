from django.urls import path
from .views import SignUp, Login, Logout, AdminSignUp, AdminLogin

urlpatterns=[
    path('', Login, name='login'),
    path('signup/', SignUp, name='signup'),
    path('logout/', Logout, name='logout'),
    path('admin_signup/', AdminSignUp, name='admin_signup'),
    path('admin_login/', AdminLogin, name='admin_login'),
    # path('products/<int:idprod>', views.ProductDetails.as_view(), name='product_details')
]