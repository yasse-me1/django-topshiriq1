from django.shortcuts import render

from django.shortcuts import render, get_object_or_404
from .models import Product
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from .forms import ProductForm
from django.urls import reverse_lazy


def product_list(request):
    products = Product.objects.all()
    return render(request, "product_list.html", {"products": products})


def product_detail(request, slug):
    products = get_object_or_404(Product, slug=slug)
    return render(request, "product_detail.html", {"product": products})


class ProductCreateView(CreateView):
    model = Product
    form_class = ProductForm
    template_name = "add_product.html"
    success_url = reverse_lazy("product_list")


class ProductUpdateView(UpdateView):
    model = Product
    form_class = ProductForm
    template_name = "edit_product.html"
    success_url = reverse_lazy("product_list")


class ProductDeleteView(DeleteView):
    model = Product
    template_name = "product_confirm_delete.html"
    success_url = reverse_lazy("product_list")
