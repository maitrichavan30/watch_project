from django.db import models

class Watch(models.Model):
    CATEGORY_CHOICES = [('Men', 'Men'), ('Women', 'Women'), ('Couple', 'Couple')]
    name = models.CharField(max_length=100)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)
    description = models.TextField()
    price = models.IntegerField()
    rating = models.FloatField()
    image_url = models.CharField(max_length=500, default="https://via.placeholder.com/300")
    is_stock = models.BooleanField(default=True)

    def _str_(self):
        return self.name