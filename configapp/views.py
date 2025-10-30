from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Category, Product, Suppliers, Order_details, Orders
from .forms import CategoryForm, ProductForm, SuppliersForm, Order_detailsForm, OrdersForm


def add_category(request):
    if request.method == 'POST':
        form = CategoryForm(request.POST)
        if form.is_valid():
            # Ma'lumotlarni olish
            category_data = form.cleaned_data

            # Category yaratish
            category = Category.objects.create(
                category_name=category_data['category_name'],
                description=category_data['description']
            )

            messages.success(request, f'"{category.category_name}" kategoriyasi muvaffaqiyatli qo\'shildi!')
            return redirect('home')
        else:
            # Validatsiya xatolari
            messages.error(request, 'Formani to\'g\'ri to\'ldiring!')
    else:
        form = CategoryForm()

    return render(request, 'add_category.html', {'form': form})


def add_product(request):
    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES)
        if form.is_valid():

            product_data = form.cleaned_data


            product = Product.objects.create(
                product_name=product_data['product_name'],
                unit_price=product_data['unit_price'],
                category=product_data['category'],
                suppliers=product_data['suppliers'],
                photo=product_data['photo']
            )

            messages.success(request, f'"{product.product_name}" mahsuloti muvaffaqiyatli qo\'shildi!')
            return redirect('home')
        else:
            messages.error(request, 'Formani to\'g\'ri to\'ldiring!')
    else:
        form = ProductForm()

    return render(request, "add_product.html", {"form": form})


def add_suppliers(request):
    if request.method == 'POST':
        form = SuppliersForm(request.POST)
        if form.is_valid():
            # Ma'lumotlarni olish
            supplier_data = form.cleaned_data

            # Supplier yaratish
            supplier = Suppliers.objects.create(
                company_name=supplier_data['company_name'],
                contact_name=supplier_data['contact_name'],
                contact_title=supplier_data['contact_title'],
                address=supplier_data['address'],
                city=supplier_data['city'],
                region=supplier_data['region'],
                country=supplier_data['country'],
                phone=supplier_data['phone']
            )

            messages.success(request, f'"{supplier.company_name}" yetkazib beruvchi muvaffaqiyatli qo\'shildi!')
            return redirect('home')
        else:
            messages.error(request, 'Formani to\'g\'ri to\'ldiring!')
    else:
        form = SuppliersForm()

    return render(request, "add_suppliers.html", {"form": form})


def add_order_details(request):
    if request.method == 'POST':
        form = Order_detailsForm(request.POST)
        if form.is_valid():
            # Ma'lumotlarni olish
            order_detail_data = form.cleaned_data

            # Order_detail yaratish
            order_detail = Order_details.objects.create(
                product=order_detail_data['product'],
                unit_price=order_detail_data['unit_price'],
                quantity=order_detail_data['quantity']
            )

            messages.success(request,
                             f'"{order_detail.product.product_name}" buyurtma tafsiloti muvaffaqiyatli qo\'shildi!')
            return redirect('home')
        else:
            messages.error(request, 'Formani to\'g\'ri to\'ldiring!')
    else:
        form = Order_detailsForm()

    return render(request, "add_order_details.html", {"form": form})


def add_orders(request):
    if request.method == 'POST':
        form = OrdersForm(request.POST)
        if form.is_valid():

            order_data = form.cleaned_data


            order = Orders.objects.create(
                order_date=order_data['order_date'],
                required_date=order_data['required_date'],
                order_dtls=order_data['order_dtls']
            )

            messages.success(request, f'#{order.id} raqamli buyurtma muvaffaqiyatli qo\'shildi!')
            return redirect('home')
        else:
            messages.error(request, 'Formani to\'g\'ri to\'ldiring!')
    else:
        form = OrdersForm()

    return render(request, "add_orders.html", {"form": form})
from django.shortcuts import render
from .models import Category, Product

def index(request):
    cat = Category.objects.all()
    pro = Product.objects.all()
    content = {
        "cat": cat,
        "pro": pro,
    }
    return render(request, 'index.html', content)

def category(request, pk):
    pro = Product.objects.filter(category=pk)
    category = Category.objects.all()
    content = {
        "pro": pro,
        "category": category
    }
    return render(request, 'category.html', content)

# ... qolgan funksiyalar (add_category, add_product, va h.k.) ...