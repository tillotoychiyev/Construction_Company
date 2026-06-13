from django.contrib.auth.models import User
from django.db import models

class ConstructionCompany(models.Model):
    name = models.CharField(max_length=150, unique=True,
                            verbose_name='Kompaniya anomi')
    class Meta:
        verbose_name='Kompaniya'
        verbose_name_plural='Kompaniyalar'
    def __str__(self):
        return self.name

class Building(models.Model):
    name = models.CharField(max_length=100, verbose_name='Bino nomi')
    height = models.IntegerField(default=10, verbose_name='Bino balandiligi')
    address = models.CharField(max_length=50, verbose_name='Bino manzili')
    company = models.ForeignKey(ConstructionCompany, on_delete=models.SET_NULL,
    null=True, related_name='buildings', verbose_name='Kompaniya')

    class Meta:
        verbose_name = 'Bino'
        verbose_name_plural = 'Binolar'

    def __str__(self):
        return self.name

class Comment(models.Model):
    user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True,  verbose_name='foydalanuvchi nomi')
    text = models.TextField(max_length=500, verbose_name='Izoh')
    create = models.DateTimeField(auto_now_add=True, verbose_name='izoh vaqti')
    building = models.ForeignKey(Building, on_delete=models.CASCADE, null=True, related_name='comments')

    class Meta:
        verbose_name = 'Izoh'
        verbose_name_plural = 'Izohlar'

    def __str__(self):
        return self.text