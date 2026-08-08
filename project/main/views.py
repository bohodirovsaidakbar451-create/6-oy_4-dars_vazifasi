from django.shortcuts import render
from django.http import HttpRequest

from .models import *

def all_menu(request: HttpRequest):
    all_product = Products.objects.all()
    categorys = Category.objects.all()
    context = {
        'product': all_product,
        'cat': categorys
    }
    return render(request, 'main/index.html', context)


def one_product(request: HttpRequest, pr_id: int):
    product = Products.objects.get(pk=pr_id)
    context = {'pr': product}
    return render(request, 'main/detail.html', context)