from django.contrib import admin
from django.contrib.auth.views import LogoutView
from django.urls import path

from main.views import *
from users.views import LoginView, logout_view

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home, name='home'),
    path('sections/', SectionsView.as_view(), name='sections'),
    path('products/', ProductsView.as_view(), name='products'),
    path('products/<int:pk>/update/', ProductUpdateView.as_view(), name='product-update'),
    path('products/<int:pk>/delete/', ProductDeleteView.as_view(), name='product-delete'),
    path('add-product/', AddProductView.as_view(), name='add-product'),
    path('clients/', ClientsView.as_view(), name='clients'),
    path('sells/', SellsView.as_view(), name='sells'),
    path('sells/<int:pk>/update/', SellUpdateView.as_view(), name='sell-update'),
    path('import-products/', ImportProductsView.as_view(), name='import-products'),
    path('debt-repayments/', DebtRemaypemtsView.as_view(), name='debt-repayments'),
]

urlpatterns += [
    path('login/', LoginView.as_view(), name='login'),
    path('logout/', logout_view, name='logout'),
]
