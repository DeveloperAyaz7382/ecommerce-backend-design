from django.shortcuts import render, get_object_or_404
from core.models import Banner, ExtraService, Product, SupplierRegion,CartItem,SavedItem
from django.core.paginator import Paginator
from django.shortcuts import redirect

from django.contrib.auth.models import User

#
def home(request):
    latest_5_products = Product.objects.all().order_by('-created_at')[:5]
    tech_products = Product.objects.filter(category__name='Tech').order_by('-created_at')[:8]
    interior_products = Product.objects.filter(category__name='Interior').order_by('-created_at')[:8]
    cloth_products = Product.objects.filter(category__name='Clothes').order_by('-created_at')[:10]
    
    services = ExtraService.objects.all()
    regions = SupplierRegion.objects.all()
    banner = Banner.objects.first()
    
    context = {
        'latest_5_products': latest_5_products,
        'tech_products': tech_products,
        'interior_products': interior_products,
        'cloth_products': cloth_products,
        'services': services,
        'regions': regions,
        'banner': banner,
    }
    return render(request, 'home.html', context)


def products(request):
    all_products = Product.objects.all().order_by('-created_at')
    paginator = Paginator(all_products, 12)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    return render(request, 'products.html', {'page_obj': page_obj})

def product_detail(request, slug):
    product = get_object_or_404(Product, slug=slug)
    related_products = Product.objects.filter(category=product.category).exclude(id=product.id)[:6]
    return render(request, 'product_detail.html', {
        'product': product,
        'related_products': related_products
    })

def cart(request):
    cart_items = CartItem.objects.filter(user=request.user)
    saved_items = SavedItem.objects.filter(user=request.user)

    subtotal = sum(item.product.price * item.quantity for item in cart_items)
    discount = 60
    tax = 14
    total = subtotal - discount + tax

    return render(request, "cart.html", {
        "cart_items": cart_items,
        "saved_items": saved_items,
        "subtotal": subtotal,
        "discount": discount,
        "tax": tax,
        "total": total,
    })

def remove_from_cart(request, id):
    item = get_object_or_404(CartItem, id=id, user=request.user)
    item.delete()
    return redirect("shop:cart")

def update_quantity(request, id):
    item = get_object_or_404(CartItem, id=id, user=request.user)
    qty = request.POST.get("quantity")
    if qty and int(qty) > 0:
        item.quantity = int(qty)
        item.save()
    return redirect("shop:cart")

def move_to_cart(request, id):
    if request.method == "POST":
        saved_item = get_object_or_404(SavedItem, id=id, user=request.user)
        CartItem.objects.create(user=request.user, product=saved_item.product)
        saved_item.delete()
    return redirect("shop:cart")

def move_to_saved(request, id):
    if request.method == "POST":
        cart_item = get_object_or_404(CartItem, id=id, user=request.user)
        SavedItem.objects.create(user=request.user, product=cart_item.product)
        cart_item.delete()
    return redirect("shop:cart")


def recommended_items(request):
    products = Product.objects.all()[:10]   # limit 10 items
    return render(request, "home.html", {"products": products})