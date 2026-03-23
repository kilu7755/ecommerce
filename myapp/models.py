from django.db import models

# Create your models here.


class Category(models.Model):
    name = models.CharField(max_length=50)

    def __str__(self):
        return self.name


class Product(models.Model):
    name = models.CharField(max_length=100,blank=True,null=True)
    price = models.IntegerField(blank=True,null=True)
    image = models.ImageField(upload_to="image",blank=True,null=True)
    category = models.ForeignKey(
        Category, on_delete=models.CASCADE, related_name="Product",blank=True,null=True
    )

    def __str__(self):
        return self.name
