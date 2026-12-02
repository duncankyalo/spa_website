from django.db import models


class ServiceCategory(models.Model):
    name = models.CharField(max_length=100)
    slug = models.SlugField(unique=True)
    description = models.TextField(blank=True)

    class Meta:
        verbose_name_plural = "Service Categories"

    def __str__(self):
        return self.name


class Service(models.Model):
    category = models.ForeignKey(
        ServiceCategory, on_delete=models.CASCADE, related_name='services'
    )
    name = models.CharField(max_length=150)
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    duration_minutes = models.PositiveIntegerField(help_text="Duration in minutes")
    image = models.ImageField(upload_to='services/', blank=True, null=True)
    is_featured = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.name} ({self.price})"


class Stylist(models.Model):
    name = models.CharField(max_length=120)
    role = models.CharField(max_length=120, help_text="e.g. Senior Hair Stylist, Esthetician")
    bio = models.TextField()
    photo = models.ImageField(upload_to='stylists/', blank=True, null=True)
    instagram_handle = models.CharField(max_length=100, blank=True)

    def __str__(self):
        return self.name


class PortfolioItem(models.Model):
    title = models.CharField(max_length=150)
    category = models.ForeignKey(
        ServiceCategory, on_delete=models.SET_NULL, null=True, related_name='portfolio_items'
    )
    stylist = models.ForeignKey(
        Stylist, on_delete=models.SET_NULL, null=True, blank=True
    )
    image = models.ImageField(upload_to='portfolio/')
    caption = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return self.title


class Testimonial(models.Model):
    client_name = models.CharField(max_length=100)
    service_taken = models.CharField(max_length=150, blank=True)
    quote = models.TextField()
    rating = models.PositiveSmallIntegerField(default=5, choices=[(i, f"{i} Stars") for i in range(1, 6)])

    def __str__(self):
        return f"{self.client_name} - {self.rating}★"


class BookingRequest(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('confirmed', 'Confirmed'),
        ('completed', 'Completed'),
        ('cancelled', 'Cancelled'),
    ]

    client_name = models.CharField(max_length=120)
    email = models.EmailField()
    phone = models.CharField(max_length=30)
    service = models.ForeignKey(Service, on_delete=models.SET_NULL, null=True)
    preferred_stylist = models.ForeignKey(
        Stylist, on_delete=models.SET_NULL, null=True, blank=True
    )
    preferred_date = models.DateField()
    preferred_time = models.TimeField()
    notes = models.TextField(blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.client_name} - {self.service} on {self.preferred_date}"