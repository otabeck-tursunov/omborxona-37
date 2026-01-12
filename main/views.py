from django.db.models import ExpressionWrapper, F
from django.shortcuts import render, redirect, get_object_or_404
from django.views import View

from .models import *


def home(request):
    return redirect('sections')


class SectionsView(View):
    def get(self, request):
        return render(request, "sections.html")


class ProductsView(View):
    def get(self, request):
        products = Product.objects.annotate(
            value=ExpressionWrapper(
                F('quantity') * F('sell_price'),
                output_field=models.FloatField()
            ),
        ).order_by('-value')

        context = {
            'products': products
        }
        return render(request, "products.html", context)


class AddProductView(View):
    def post(self, request):
        Product.objects.create(
            name=request.POST.get('name'),
            brand=request.POST.get('brand'),
            sell_price=request.POST.get('sell_price'),
            quantity=request.POST.get('quantity'),
            unit=request.POST.get('unit')
        )
        return redirect('products')


class ProductUpdateView(View):
    def get(self, request, pk):
        product = get_object_or_404(Product, pk=pk)
        context = {
            'product': product
        }
        return render(request, "product-update.html", context)

    def post(self, request, pk):
        product = get_object_or_404(Product, pk=pk)
        product.name = request.POST.get('name')
        product.brand = request.POST.get('brand')
        product.buy_price = request.POST.get('buy_price') if request.POST.get('buy_price') != "" else None
        product.sell_price = request.POST.get('sell_price')
        product.quantity = request.POST.get('quantity')
        product.unit = request.POST.get('unit')
        product.save()
        return redirect('products')


class ProductDeleteView(View):
    def get(self, request, pk):
        product = get_object_or_404(Product, pk=pk)
        context = {
            'product': product
        }
        return render(request, "product-delete.html", context)

    def post(self, request, pk):
        product = get_object_or_404(Product, pk=pk)
        product.delete()
        return redirect('products')


class ClientsView(View):
    def get(self, request):
        clients = Client.objects.all()
        context = {
            "clients": clients
        }
        return render(request, "clients.html", context)

    def post(self, request):
        Client.objects.create(
            name=request.POST.get('name'),
            shop_name=request.POST.get('shop_name'),
            phone_number=request.POST.get('phone_number'),
            address=request.POST.get('address'),
            debt=request.POST.get('debt'),
        )
        return self.get(request)


class SellsView(View):
    def get(self, request):
        sells = Sell.objects.all()
        products = Product.objects.order_by('name')
        clients = Client.objects.order_by('name')
        context = {
            "sells": sells,
            "products": products,
            'clients': clients
        }
        return render(request, 'sells.html', context)

    def post(self, request):
        product = get_object_or_404(Product, pk=request.POST.get('product_id'))
        client = get_object_or_404(Client, pk=request.POST.get('client_id'))
        quantity = float(request.POST.get('quantity')) if request.POST.get('quantity') != "" else None
        debt_price = float(request.POST.get('debt_price')) if request.POST.get('debt_price') != "" else None

        if product.quantity < quantity:
            pass

        sell = Sell.objects.create(
            product=product,
            client=client,
            quantity=quantity,
            total_price=request.POST.get('total_price'),
            paid_price=request.POST.get('paid_price'),
            debt_price=debt_price,
            details=request.POST.get('details'),
        )

        product.quantity -= quantity
        product.save()

        client.debt += debt_price
        client.save()

        return self.get(request)


class SellUpdateView(View):
    def get(self, request, pk):
        sell = get_object_or_404(Sell, pk=pk)

        products = Product.objects.order_by('name')
        clients = Client.objects.order_by('name')

        context = {
            'sell': sell,
            'products': products,
            'clients': clients
        }
        return render(request, "sell-update.html", context)

    def post(self, request, pk):
        sell = get_object_or_404(Sell, pk=pk)

        product = get_object_or_404(Product, pk=request.POST.get('product_id'))
        client = get_object_or_404(Client, pk=request.POST.get('client_id'))

        sell.product = product
        sell.client = client
        sell.quantity = request.POST.get('quantity')
        sell.total_price = request.POST.get('total_price')
        sell.paid_price = request.POST.get('paid_price')
        sell.debt_price = request.POST.get('debt_price')
        sell.details = request.POST.get('details')
        sell.save()

        return redirect('sells')


class ImportProductsView(View):
    def get(self, request):
        import_products = ImportProduct.objects.all()
        products = Product.objects.order_by('name')
        context = {
            'import_products': import_products,
            'products': products
        }
        return render(request, 'import-products.html', context)

    def post(self, request):
        product = get_object_or_404(Product, pk=request.POST.get('product_id'))

        ImportProduct.objects.create(
            product=product,
            quantity=request.POST.get('quantity'),
            buy_price=request.POST.get('buy_price'),
            details=request.POST.get('details')
        )
        return self.get(request)


class DebtRemaypemtsView(View):
    def get(self, request):
        debt_repayments = DebtRepayment.objects.order_by('-created_at')
        clients = Client.objects.order_by('name')

        context = {
            'debt_repayments': debt_repayments,
            'clients': clients
        }

        return render(request, 'debt-repayments.html', context)

    def post(self, request):
        client = get_object_or_404(Client, pk=request.POST.get('client_id'))
        DebtRepayment.objects.create(
            client=client,
            amount=request.POST.get('amount'),
            info=request.POST.get('info'),
        )
        return self.get(request)
