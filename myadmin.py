from django.contrib import admin
from models import Customer, Product, Order, OrderItem

@admin.register(Customer)
class CustomerAdmin(admin.ModelAdmin):
    list_display = ('id', 'first_name', 'last_name', 'email', 'phone')
    search_fields = ('first_name', 'last_name', 'email')


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'price', 'stock')  # Διορθώθηκε σε 'stock'
    list_editable = ('price', 'stock')               # Διορθώθηκε σε 'stock'
    search_fields = ('name',)


class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 1


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('id', 'customer', 'created_at') # Διορθώθηκε σε 'created_at' και αφαιρέθηκε το status
    list_filter = ('created_at',)                   # Διορθώθηκε σε 'created_at'
    search_fields = ('customer__last_name',)
    inlines = [OrderItemInline]