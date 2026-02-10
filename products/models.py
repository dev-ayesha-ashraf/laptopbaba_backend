from django.db import models

from django.utils.text import slugify

class Laptop(models.Model):
    name = models.CharField(max_length=255)
    brand = models.CharField(max_length=100)
    model_number = models.CharField(max_length=100, blank=True, null=True)
    series = models.CharField(max_length=100, blank=True, null=True)
    release_date = models.DateField(blank=True, null=True)
    os = models.CharField(max_length=50, blank=True, null=True)
    rating = models.DecimalField(max_digits=3, decimal_places=1, blank=True, null=True)
    user_rating_count = models.IntegerField(default=0)
    color = models.CharField(max_length=100, blank=True, null=True)
    stock_available = models.BooleanField(default=True)
    available_in_stores = models.IntegerField(default=1)
    slug = models.SlugField(max_length=255, unique=True, blank=True)

    def save(self, *args, **kwargs):
        if not self.slug:
            base_slug = slugify(self.name)
            slug = base_slug
            counter = 1
            while Laptop.objects.filter(slug=slug).exclude(pk=self.pk).exists():
                slug = f"{base_slug}-{counter}"
                counter += 1
            self.slug = slug
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name

class PerformanceSpecs(models.Model):
    laptop = models.OneToOneField(Laptop, on_delete=models.CASCADE, related_name='performance_specs')
    processor = models.CharField(max_length=255, blank=True, null=True)
    processor_generation = models.CharField(max_length=50, blank=True, null=True)
    clock_speed = models.CharField(max_length=50, blank=True, null=True)
    ram = models.CharField(max_length=50, blank=True, null=True)
    ram_type = models.CharField(max_length=50, blank=True, null=True)
    gpu = models.CharField(max_length=255, blank=True, null=True)
    cores = models.IntegerField(blank=True, null=True)
    
    def __str__(self):
        return f"Performance Specs - {self.laptop.name}"

class DisplaySpecs(models.Model):
    laptop = models.OneToOneField(Laptop, on_delete=models.CASCADE, related_name='display_specs')
    screen_size = models.CharField(max_length=50, blank=True, null=True)
    resolution = models.CharField(max_length=100, blank=True, null=True)
    refresh_rate = models.CharField(max_length=50, blank=True, null=True)
    brightness = models.CharField(max_length=50, blank=True, null=True)
    ntsc_percentage = models.CharField(max_length=50, blank=True, null=True)
    panel_type = models.CharField(max_length=100, blank=True, null=True)
    viewing_angle_technology = models.CharField(max_length=255, blank=True, null=True)
    anti_glare = models.BooleanField(default=False)
    narrow_borders = models.BooleanField(default=False)
    
    def __str__(self):
        return f"Display Specs - {self.laptop.name}"

class DesignSpecs(models.Model):
    laptop = models.OneToOneField(Laptop, on_delete=models.CASCADE, related_name='design_specs')
    thickness = models.CharField(max_length=50, blank=True, null=True)
    weight = models.CharField(max_length=50, blank=True, null=True)
    
    def __str__(self):
        return f"Design Specs - {self.laptop.name}"

class StorageSpecs(models.Model):
    laptop = models.OneToOneField(Laptop, on_delete=models.CASCADE, related_name='storage_specs')
    storage_type = models.CharField(max_length=50, blank=True, null=True)
    storage_capacity = models.CharField(max_length=100, blank=True, null=True)
    
    def __str__(self):
        return f"Storage Specs - {self.laptop.name}"

class BatterySpecs(models.Model):
    laptop = models.OneToOneField(Laptop, on_delete=models.CASCADE, related_name='battery_specs')
    capacity = models.CharField(max_length=50, blank=True, null=True)
    battery_life = models.CharField(max_length=100, blank=True, null=True)
    charging_wattage = models.CharField(max_length=50, blank=True, null=True)
    fast_charging = models.BooleanField(default=False)
    
    def __str__(self):
        return f"Battery Specs - {self.laptop.name}"

class GeneralSpecs(models.Model):
    laptop = models.OneToOneField(Laptop, on_delete=models.CASCADE, related_name='general_specs')
    warranty = models.CharField(max_length=255, blank=True, null=True)
    
    def __str__(self):
        return f"General Specs - {self.laptop.name}"

class LaptopImage(models.Model):
    laptop = models.ForeignKey(Laptop, on_delete=models.CASCADE, related_name='images')
    image = models.ImageField(upload_to='laptop_images/')
    alt_text = models.CharField(max_length=255, blank=True, null=True)

class LaptopAffiliate(models.Model):
    laptop = models.ForeignKey(Laptop, on_delete=models.CASCADE, related_name='affiliate_links')
    store_name = models.CharField(max_length=100)
    url = models.URLField()
    price = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
