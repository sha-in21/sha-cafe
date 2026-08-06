from django.db import models


class Order(models.Model):
    customer_name = models.CharField(max_length=100)
    phone = models.CharField(max_length=15)
    dish_name = models.CharField(max_length=100)
    quantity = models.PositiveIntegerField()
    address = models.TextField()
    order_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.customer_name


class Feedback(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    subject = models.CharField(max_length=200)
    message = models.TextField()
    submitted_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name
