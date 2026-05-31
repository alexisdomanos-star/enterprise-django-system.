
from django.db import models
from django.core.exceptions import ValidationError

class Customer(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=20, blank=True, null=True)

    class Meta:
        app_label = 'admin'

    def __str__(self):
        return f"{self.first_name} {self.last_name}"


class Product(models.Model):
    name = models.CharField(max_length=200)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    stock = models.IntegerField()

    class Meta:
        app_label = 'admin'

    def __str__(self):
        return self.name


class Order(models.Model):
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        app_label = 'admin'

    def __str__(self):
        return f"Order {self.id} by {self.customer}"


class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name='items')
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.IntegerField()

    class Meta:
        app_label = 'admin'

    def clean(self):
        # Έλεγχος αν η ποσότητα της παραγγελίας ξεπερνάει το απόθεμα
        if self.quantity > self.product.stock:
            raise ValidationError(f"Δεν υπάρχει αρκετό απόθεμα για το προϊόν {self.product.name}. Διαθέσιμο: {self.product.stock}")

    def save(self, *args, **kwargs):
        self.full_clean()
        # Αυτόματη μείωση του αποθέματος κατά την αποθήκευση της παραγγελίας
        if not self.pk:  # Μόνο αν είναι νέα εγγραφή
            self.product.stock -= self.quantity
            self.product.save()
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.quantity} x {self.product.name}"