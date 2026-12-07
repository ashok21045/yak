from django.db import models
import uuid
# Create your models here.

class MenuItem(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()
    price = models.DecimalField(max_digits=6, decimal_places=2)
    image = models.ImageField(upload_to='menu_images/', null=True, blank=True)

    def __str__(self):
        return self.name


class Table(models.Model):
    name = models.CharField(max_length=50, unique=True)
    capacity = models.IntegerField(null=True, blank=True)

    def __str__(self):
        
        return self.name


class Order(models.Model):
    table = models.ForeignKey(Table, on_delete=models.PROTECT)
    class StatusChoice(models.TextChoices):
        SERVED = 's' , 'Served'
        PREPARING = 'p' , 'Preparing'
        READY = 'r' , 'Ready'
    
    status = models.CharField(max_length=1, choices= StatusChoice, default=StatusChoice.PREPARING) 
    total = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True) 
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Table: {self.table.name} - Status: {self.status}"

class OrderItem(models.Model):

    menu_item = models.ForeignKey(MenuItem, on_delete=models.PROTECT)
    quantity = models.PositiveIntegerField(default=1)
    total_price = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    order = models.ForeignKey(Order, on_delete=models.CASCADE, null=True, blank=True, related_name='order_items')

    def __str__(self):
        return f"{self.quantity} x {self.menu_item.name} for ${self.total_price}"

class Payment(models.Model):

    class STATUS(models.TextChoices):
        PENDING = 'pending', 'Pending'
        COMPLETED = 'completed', 'Completed'
        FAILED = 'failed', 'Failed'
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    amount = models.IntegerField(default=0, help_text="Amount in paisa")
    order = models.OneToOneField(Order, on_delete=models.PROTECT, related_name='payment')
    status = models.CharField(max_length=10, choices=STATUS.choices, default=STATUS.PENDING)

    # khalti fields
    pidx = models.CharField(max_length=100, null=True, blank=True, unique=True, help_text="Payment ID from Khalti")

    def __str__(self):
        return f"Payment of ${self.amount} for Order ID: {self.order.id}"