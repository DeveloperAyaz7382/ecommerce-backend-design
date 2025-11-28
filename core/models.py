from django.db import models
from django.contrib.auth.models import User
from django.utils.text import slugify

# ============================
# CATEGORY
# ============================
class Category(models.Model):
    name = models.CharField(max_length=100, default="General")
    slug = models.SlugField(unique=True, blank=True)
    image = models.ImageField(upload_to='category/', null=True, blank=True, default='category/default.jpg')

    class Meta:
        verbose_name_plural = "Categories"

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name

# ============================
# PRODUCT
# ============================
class Product(models.Model):
    name = models.CharField(max_length=200, default="Unnamed Product")
    description = models.TextField(default="No description available.")
    slug = models.SlugField(unique=True, blank=True, max_length=255)
    image = models.ImageField(upload_to='imgs/', blank=True, default='imgs/default.jpg')
    stock = models.PositiveIntegerField(default=0)
    features = models.TextField(blank=True, default="No features available.")
    price = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    previous_price = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    discount = models.PositiveIntegerField(null=True, blank=True, default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    category = models.ForeignKey(Category, related_name="products", on_delete=models.CASCADE, null=True, blank=True)

    def save(self, *args, **kwargs):
        if not self.slug:
            base_slug = slugify(self.name)
            slug = base_slug
            counter = 1

            while Product.objects.filter(slug=slug).exists():
                slug = f"{base_slug}-{counter}"
                counter += 1

            self.slug = slug

        if not self.category:
            default_category, created = Category.objects.get_or_create(name="General")
            self.category = default_category

        super().save(*args, **kwargs)

    def __str__(self):
        return self.name

# ============================
# BANNER
# ============================
class Banner(models.Model):
    title = models.CharField(max_length=255, default="Default Banner")
    subtitle = models.CharField(max_length=255, blank=True, null=True, default="Subtitle here")
    description = models.TextField(blank=True, null=True, default="Banner description")
    image = models.ImageField(upload_to='banners/', default='banners/default.jpg')
    link = models.URLField(max_length=255, default="#")
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.title

# ============================
# EXTRA SERVICES
# ============================
class ExtraService(models.Model):
    title = models.CharField(max_length=255, default="Service Title")
    description = models.TextField(blank=True, default="Service description")
    icon = models.CharField(max_length=255, blank=True, default="icon-default.png")

    def __str__(self):
        return self.title

# ============================
# CART ITEM
# ============================
class CartItem(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)
    session_key = models.CharField(max_length=255, null=True, blank=True)  # For guest users
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)
    added_at = models.DateTimeField(auto_now_add=True)

    def subtotal(self):
        return self.product.price * self.quantity

    def __str__(self):
        return f"{self.product.name} x {self.quantity}"

# ============================
# SAVED ITEMS (Wishlist)
# ============================
class SavedItem(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    saved_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Saved: {self.product.name}"

# ============================
# SUPPLIER REGION
# ============================
class SupplierRegion(models.Model):
    country_name = models.CharField(max_length=100, default="Unknown")
    domain = models.CharField(max_length=100, default="example.com")
    flag = models.ImageField(upload_to="flags/", default="flags/default.png")

    def __str__(self):
        return self.country_name
