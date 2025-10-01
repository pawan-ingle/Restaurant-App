from django.db import models

# Create your models here.
class ItemList(models.Model):
    Category_name = models.CharField(max_length=30)

    def __str__(self):
        return self.Category_name


class Items(models.Model):
    Item_name = models.CharField(max_length=30)
    description = models.TextField(blank=False)
    price = models.IntegerField()
    category = models.ForeignKey(
        ItemList,
        related_name="items",   # ✅ changed to avoid clash
        on_delete=models.CASCADE
    )
    Image = models.ImageField(upload_to='Items/')

    def __str__(self):
        return self.Item_name


class AboutUs(models.Model):
    description = models.TextField(blank=False)

    def __str__(self):
        return "About Us Section"


class Feedback(models.Model):
    User_name = models.CharField(max_length=30)
    Description = models.TextField(blank=False)
    Rating = models.IntegerField()
    Image = models.ImageField(upload_to='Items/', default='Items/default.jpg')  # ✅ default


    def __str__(self):
        return f"{self.User_name} - {self.Rating}"


class BookTable(models.Model):
    Name = models.CharField(max_length=100, default='Unknown')
    Phone_number = models.CharField(max_length=20, default=0000000000)
    Email = models.EmailField()
    Total_Person = models.IntegerField(default=1)
    Booking_date = models.DateField()

    def __str__(self):
        return f"{self.Name} - {self.Booking_date}"