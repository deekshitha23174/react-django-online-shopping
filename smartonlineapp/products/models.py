from django.db import models

class Category(models.Model):
    catid = models.AutoField(primary_key=True)
    catname = models.CharField(max_length=20)

    def __str__(self):
        return self.catname


class Products(models.Model):
    prono = models.AutoField(primary_key=True)
    proname = models.CharField(max_length=50, null=True)
    price = models.IntegerField()
    stock = models.IntegerField()

    category = models.ForeignKey(
        Category,
        null=True,
        on_delete=models.SET_NULL
    )

    picture = models.ImageField(
        upload_to='media/images/',
        null=True,
        blank=True
    )

    def __str__(self):
        return self.proname or str(self.prono)