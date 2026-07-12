from django.db import models

class Mijoz(models.Model):
    ism = models.CharField(max_length=100)
    telefon = models.CharField(max_length=20, unique=True)

class Buyurtma(models.Model):
    mijoz = models.ForeignKey(Mijoz, on_delete=models.CASCADE, related_name="buyurtmalar")
    mahsulot_nomi = models.CharField(max_length=150)
    narx = models.IntegerField()
    chegirma_narx = models.IntegerField()
    miqdor = models.IntegerField()
    yaratilgan_vaqt = models.DateTimeField(auto_now_add=True)