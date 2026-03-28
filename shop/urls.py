from django.contrib import admin
from django.urls import path
from shopapp import views
from django.conf import settings
from django.conf.urls.static import static
from django.views.generic import RedirectView

# from django.urls import path
# from . import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('products/add/', views.ProductCreateView.as_view(),
         name="product_add"),  # add birinchi bo'lishi kerak
    path('products/<slug:slug>/', views.product_detail, name="product_detail"),
    path('products/<int:pk>/edit/',
         views.ProductUpdateView.as_view(), name="product_edit"),
    path('products/<int:pk>/delete/',
         views.ProductDeleteView.as_view(), name="product_delete"),
    path('products/', views.product_list, name="product_list"),
    path('', RedirectView.as_view(pattern_name='product_list', permanent=False)),
]
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL,
                          document_root=settings.MEDIA_ROOT)
