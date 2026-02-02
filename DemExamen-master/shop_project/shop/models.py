from django.db import models

class Unit(models.Model):
    name = models.CharField(max_length=50)

class Supplier(models.Model):
    name = models.CharField(max_length=100)

class Manufacturer(models.Model):
    name = models.CharField(max_length=100)


class Category(models.Model):
    name = models.CharField(max_length=100)

class Role(models.Model):
    name = models.CharField(max_length=50)

class Status(models.Model):
    name = models.CharField(max_length=50)

class Product(models.Model):
    article = models.CharField(max_length=50)
    name = models.CharField(max_length=200)
    unit = models.ForeignKey(Unit, on_delete=models.CASCADE)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    supplier = models.ForeignKey(Supplier, on_delete=models.CASCADE)
    manufacturer = models.ForeignKey(Manufacturer, on_delete=models.CASCADE)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    discount = models.DecimalField(max_digits=5, decimal_places=2, default=0.00)
    stock_quantity = models.IntegerField()
    description = models.TextField()
    photo = models.TextField()

class PickupPoint(models.Model):
    index = models.CharField(max_length=10)
    city = models.CharField(max_length=100)
    street = models.CharField(max_length=200)
    house = models.CharField(max_length=10)

class User(models.Model):
    role = models.ForeignKey(Role, on_delete=models.CASCADE)
    full_name = models.CharField(max_length=200)
    login = models.CharField(max_length=100)
    password = models.CharField(max_length=128)

class Client(models.Model):
    name = models.CharField(max_length=200)

class Order(models.Model):
    order_number = models.CharField(max_length=50)
    date_order = models.DateField()
    date_delivery = models.DateField()
    pickup_point = models.ForeignKey(PickupPoint, on_delete=models.CASCADE)
    client = models.ForeignKey(Client, on_delete=models.CASCADE)
    code_for_pickup = models.CharField(max_length=50)
    status = models.ForeignKey(Status, on_delete=models.CASCADE)

class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField()


