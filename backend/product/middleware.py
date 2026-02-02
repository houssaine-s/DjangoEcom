from django.conf import settings
from django.shortcuts import redirect
from django.utils.deprecation import MiddlewareMixin

# class MergeCartMiddleware(MiddlewareMixin):
#     def process_request(self, request):
#         if request.user.is_authenticated and 'cart' in request.session:
#             from django.urls import reverse
#             return redirect(reverse('merge_cart'))
#         return None
