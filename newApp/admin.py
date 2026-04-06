from django.contrib import admin
from .models import Feedback, Product, Store, ProductCertificate

admin.site.register(Product)
admin.site.register(Store)
admin.site.register(ProductCertificate)
admin.site.register(Feedback)