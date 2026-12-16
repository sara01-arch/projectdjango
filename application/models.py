from django.db import models

# Create your models here.

class Category(models.Model):
    category_slug = models.SlugField(unique=True, null=True, blank=True)
    category_name = models.CharField(max_length=250, null=True, blank=True)

    def __str__(self):
        return(f"{self.category_name}")


class Ingredient(models.Model):
    ingredient_name = models.CharField(max_length=250, null=True, blank=True)

    def __str__(self):
        return(f"{self.ingredient_name}")


class Product(models.Model):
    product_slug = models.SlugField(unique=True, null=True, blank=True)
    product_name = models.CharField(max_length=250, null=True, blank=True)
    product_desc = models.TextField(null=True, blank=True)
    product_price = models.DecimalField(max_digits=5, decimal_places=2, null=True)
    product_image = models.ImageField(upload_to="product/", null=True, blank=True)
    # Many-to-one
    product_category = models.ForeignKey(Category, on_delete=models.CASCADE, null=True, blank=True)
    # Many-to-many
    product_ingredients = models.ManyToManyField(Ingredient, null=True, blank=True)

    def __str__(self):
        return(f"{self.product_name}")

class Sale(models.Model):
     sale_product = models.OneToOneField(Product, on_delete=models.CASCADE, null=True, blank=True)
     sale_percentage = models.IntegerField(null=True, blank=True)

     def __str__(self):
             return(f"{self.sale_product.product_name} - {self.sale_percentage}%")

     @property
     def price_sale(self):
          if self.sale_percentage and self.sale_product.product_price:
               ulja = (self.sale_product.product_price*self.sale_percentage)/100
               new_price = self.sale_product.product_price - ulja
               return new_price
          else:
               return None
                    
     
class Contact(models.Model):
    contact_name = models.CharField(max_length=250)
    contact_surname = models.CharField(max_length=250)
    contact_email = models.EmailField()
    contact_comment = models.TextField()
    contact_terms = models.BooleanField(default=False)

    def __str__(self):
            return(f"{self.contact_name} {self.contact_surname}")

