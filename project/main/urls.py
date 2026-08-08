from django.urls import path
from .views import *

urlpatterns = [

    path('', all_menu, name='menu'),
    path('detail/<int:pr_id>/', one_product, name='detail'),
]