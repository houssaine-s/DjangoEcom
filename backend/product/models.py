from django.db import models
from django.conf import settings


class Product(models.Model):
    nom = models.CharField(max_length=255)
    description = models.TextField()
    prix = models.DecimalField(max_digits=10, decimal_places=2)
    reparation = models.BooleanField(default=False)
    quantite_stock = models.IntegerField(default=0)
    evaluation = models.DecimalField(max_digits=3, decimal_places=1)
    path = models.ImageField(upload_to='images/', null=False, blank=False)  
    type = models.CharField(max_length=50, choices=[
        ('Smartphones', 'Smartphones'),
        ('Laptops', 'Laptops'),
        ('Tablets', 'Tablets'),
        ('Desktops', 'Desktops'),
        ('Gaming Consoles', 'Gaming Consoles'),
        ('Televisions', 'Televisions'),
        ('USB', 'USB'),
        ('Mouse', 'Mouse'),
        ('Electronic Device', 'Electronic Device'),
        ('Smart Device', 'Smart Device'),
        ('Helpful Device', 'Helpful Device'),
        ('Cameras', 'Cameras'),
        ('Headphones', 'Headphones'),
        ('Speakers', 'Speakers'),
        ('Smartwatches', 'Smartwatches'),
        ('Monitors', 'Monitors'),
        ('Printers', 'Printers'),
        ('Projectors', 'Projectors'),
        ('Routers', 'Routers'),
        ('Wearable Tech', 'Wearable Tech'),
        ('Drones', 'Drones'),
        ('VR Headsets', 'VR Headsets'),
        ('Home Assistants', 'Home Assistants'),
        ('Smart Home Devices', 'Smart Home Devices'),
        ('Portable Chargers', 'Portable Chargers'),
        ('E-Readers', 'E-Readers'),
        ('Bluetooth Trackers', 'Bluetooth Trackers'),
        ('Smart Glasses', 'Smart Glasses'),
        ('Fitness Trackers', 'Fitness Trackers'),
        ('3D Printers', '3D Printers'),
        ('Action Cameras', 'Action Cameras'),
        ('Smart Locks', 'Smart Locks'),
        ('Smart Doorbells', 'Smart Doorbells'),
        ('Robot Vacuums', 'Robot Vacuums'),
        ('Streaming Devices', 'Streaming Devices'),
        ('Soundbars', 'Soundbars'),
        ('Car Electronics', 'Car Electronics'),
        ('Network Attached Storage', 'Network Attached Storage'),
        ('Smart Thermostats', 'Smart Thermostats'),
        ('Smart Lighting', 'Smart Lighting'),
        ('Electric Scooters', 'Electric Scooters'),
        ('Security Cameras', 'Security Cameras'),
        ('Baby Monitors', 'Baby Monitors'),
        ('Kitchen Appliances', 'Kitchen Appliances'),
        ('Wearable Cameras', 'Wearable Cameras'),
        ('Gaming Accessories', 'Gaming Accessories'),
        ('PC Components', 'PC Components'),
        ('Home Theater Systems', 'Home Theater Systems'),
        ('Photo Printers', 'Photo Printers'),
        ('Barcode Scanners', 'Barcode Scanners'),
        ('Office Telephones', 'Office Telephones'),
        ('Presentation Remotes', 'Presentation Remotes'),
        ('Document Scanners', 'Document Scanners')
    ])

    def __str__(self):
        return self.nom


class DetailProduct(models.Model):
    id_product = models.ForeignKey(Product, related_name='detail_images', on_delete=models.CASCADE)
    path = models.ImageField(upload_to='images/')  # Path for additional images

    def __str__(self):
        return f"Detail of {self.id_product.nom}"


class Commande(models.Model):
    ETAT_CHOICES = [
        ('non_confirme', 'Non Confirmé'),
        ('confirme', 'Confirmé'),
        ('annule', 'Annulé'),
        ('modifie', 'Modifié'),
        ('encours', 'En Cours'),
        ('livre', 'Livré'),
    ]

    id_client = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    date_commande = models.DateField(auto_now_add=True)
    etat = models.CharField(max_length=20, choices=ETAT_CHOICES, default='non_confirme')
    localisation = models.CharField(max_length=255, default="")

    def __str__(self):
        return f"Commande {self.id}"



class LigneCommande(models.Model):
    id_commande = models.ForeignKey('Commande', on_delete=models.CASCADE)
    id_produit = models.ForeignKey('Product', on_delete=models.CASCADE, default=0)
    quantite = models.IntegerField()

    def __str__(self):
        return f"Ligne commande {self.id}"


class Facture(models.Model):
    id_commande = models.OneToOneField('Commande', on_delete=models.CASCADE)
    id_client = models.ForeignKey('user.User', on_delete=models.CASCADE)
    date = models.DateField()

    def __str__(self):
        return f"Facture {self.id}"
