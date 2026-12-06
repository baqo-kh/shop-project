from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from django.shortcuts import render, redirect, get_object_or_404

from .forms import CategoryForm, ProductForm, RegisterForm
from .models import Category, Product, Order, OrderItem



def product_list(request):
    """პროდუქტების სია — Pagination + ფილტრი კატეგორიით (GET)."""
    products = Product.objects.filter(is_available=True).select_related('category')

    category_id = request.GET.get('category')
    if category_id:
        products = products.filter(category_id=category_id)

    paginator = Paginator(products, 6)  # 6 პროდუქტი ერთ გვერდზე
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    context = {
        'page_obj': page_obj,
        'categories': Category.objects.all(),
        'selected_category': int(category_id) if category_id else None,
    }
    return render(request, 'shop/product_list.html', context)


def product_detail(request, pk):
    """პროდუქტის დეტალური გვერდი (GET)."""
    product = get_object_or_404(Product, pk=pk)
    return render(request, 'shop/product_detail.html', {'product': product})



@login_required
def product_create(request):
    """პროდუქტის დამატება — მხოლოდ ავტორიზებულ მომხმარებელს შეუძლია (GET+POST)."""
    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES)
        if form.is_valid():
            product = form.save()
            messages.success(request, f'პროდუქტი "{product.name}" წარმატებით დაემატა.')
            return redirect('product_detail', pk=product.pk)
    else:
        form = ProductForm()
    return render(request, 'shop/product_form.html', {'form': form, 'title': 'პროდუქტის დამატება'})


@login_required
def product_update(request, pk):
    """პროდუქტის რედაქტირება — მხოლოდ ავტორიზებულ მომხმარებელს შეუძლია."""
    product = get_object_or_404(Product, pk=pk)
    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES, instance=product)
        if form.is_valid():
            form.save()
            messages.success(request, 'პროდუქტი განახლდა.')
            return redirect('product_detail', pk=product.pk)
    else:
        form = ProductForm(instance=product)
    return render(request, 'shop/product_form.html', {'form': form, 'title': 'პროდუქტის რედაქტირება'})


@login_required
def product_delete(request, pk):
    """პროდუქტის წაშლა — მხოლოდ ავტორიზებულ მომხმარებელს შეუძლია."""
    product = get_object_or_404(Product, pk=pk)
    if request.method == 'POST':
        product.delete()
        messages.success(request, 'პროდუქტი წაიშალა.')
        return redirect('product_list')
    return render(request, 'shop/product_confirm_delete.html', {'product': product})


@login_required
def order_create(request, product_id):
    """ახალი შეკვეთის შექმნა კონკრეტულ პროდუქტზე (GET ფორმა / POST შექმნა)."""
    product = get_object_or_404(Product, pk=product_id)
    if request.method == 'POST':
        try:
            quantity = int(request.POST.get('quantity', 1))
        except ValueError:
            quantity = 0
        if quantity < 1 or quantity > product.stock:
            messages.error(request, f'რაოდენობა უნდა იყოს 1-დან {product.stock}-მდე.')
            return render(request, 'shop/order_confirm_create.html', {'product': product})
        order = Order.objects.create(customer=request.user)
        OrderItem.objects.create(
            order=order,
            product=product,
            quantity=quantity,
            unit_price=product.price,
        )
        messages.success(request, 'შეკვეთა წარმატებით გაფორმდა.')
        return redirect('order_detail', pk=order.pk)
    return render(request, 'shop/order_confirm_create.html', {'product': product})


@login_required
def order_list(request):
    """შემოსული მომხმარებლის საკუთარი შეკვეთები, გვერდებად (Pagination)."""
    orders = Order.objects.filter(customer=request.user).prefetch_related('items__product')
    paginator = Paginator(orders, 5)
    page_obj = paginator.get_page(request.GET.get('page'))
    return render(request, 'shop/order_list.html', {'page_obj': page_obj})


@login_required
def order_detail(request, pk):
    """შეკვეთის დეტალები — მხოლოდ მისი მფლობელისთვის (Read)."""
    order = get_object_or_404(Order, pk=pk, customer=request.user)
    return render(request, 'shop/order_detail.html', {'order': order})


@login_required
def order_update(request, pk):
    """შეკვეთის რაოდენობების შეცვლა და სტატუსის გაუქმება (Update)."""
    order = get_object_or_404(Order, pk=pk, customer=request.user)
    if order.status != 'pending':
        messages.error(request, 'შეცვლა შესაძლებელია მხოლოდ Pending სტატუსის შეკვეთაზე.')
        return redirect('order_detail', pk=order.pk)

    if request.method == 'POST':
        errors = []
        updates = []
        for item in order.items.select_related('product'):
            raw = request.POST.get(f'quantity_{item.id}', item.quantity)
            try:
                qty = int(raw)
            except ValueError:
                qty = 0
            if qty < 1 or qty > item.product.stock:
                errors.append(f'{item.product.name}: რაოდენობა უნდა იყოს 1-დან {item.product.stock}-მდე.')
            else:
                updates.append((item, qty))
        if errors:
            for e in errors:
                messages.error(request, e)
        else:
            for item, qty in updates:
                item.quantity = qty
                item.save()
            if request.POST.get('cancel_order'):
                order.status = 'cancelled'
                order.save()
            messages.success(request, 'შეკვეთა განახლდა.')
            return redirect('order_detail', pk=order.pk)
    return render(request, 'shop/order_form.html', {'order': order})


@login_required
def order_delete(request, pk):
    """შეკვეთის წაშლა — მხოლოდ მფლობელს შეუძლია (Delete)."""
    order = get_object_or_404(Order, pk=pk, customer=request.user)
    if request.method == 'POST':
        order.delete()
        messages.success(request, 'შეკვეთა წაიშალა.')
        return redirect('order_list')
    return render(request, 'shop/order_confirm_delete.html', {'order': order})


# ---------------------------------------------------------------------------
# Category CRUD
# ---------------------------------------------------------------------------

def category_list(request):
    """კატეგორიების სია — ყველასთვის ხელმისაწვდომი, Pagination-ით (Read)."""
    paginator = Paginator(Category.objects.all(), 6)
    page_obj = paginator.get_page(request.GET.get('page'))
    return render(request, 'shop/category_list.html', {'page_obj': page_obj})


def category_detail(request, pk):
    """კატეგორიის დეტალები და მასში შემავალი პროდუქტები (Read)."""
    category = get_object_or_404(Category, pk=pk)
    paginator = Paginator(category.products.all(), 6)
    page_obj = paginator.get_page(request.GET.get('page'))
    return render(request, 'shop/category_detail.html', {'category': category, 'page_obj': page_obj})


@login_required
def category_create(request):
    if request.method == 'POST':
        form = CategoryForm(request.POST)
        if form.is_valid():
            category = form.save()
            messages.success(request, f'კატეგორია "{category.name}" დაემატა.')
            return redirect('category_detail', pk=category.pk)
    else:
        form = CategoryForm()
    return render(request, 'shop/category_form.html', {'form': form, 'title': 'კატეგორიის დამატება'})


@login_required
def category_update(request, pk):
    category = get_object_or_404(Category, pk=pk)
    if request.method == 'POST':
        form = CategoryForm(request.POST, instance=category)
        if form.is_valid():
            form.save()
            messages.success(request, 'კატეგორია განახლდა.')
            return redirect('category_detail', pk=category.pk)
    else:
        form = CategoryForm(instance=category)
    return render(request, 'shop/category_form.html', {'form': form, 'title': 'კატეგორიის რედაქტირება'})


@login_required
def category_delete(request, pk):
    category = get_object_or_404(Category, pk=pk)
    if request.method == 'POST':
        category.delete()
        messages.success(request, 'კატეგორია წაიშალა.')
        return redirect('category_list')
    return render(request, 'shop/category_confirm_delete.html', {'category': category})



def register(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'რეგისტრაცია წარმატებით დასრულდა!')
            return redirect('product_list')
    else:
        form = RegisterForm()
    return render(request, 'registration/register.html', {'form': form})
