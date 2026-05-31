from django.contrib import admin
from django.urls import path
import myadmin  # Φορτώνει τους πίνακες Customers, Products, Orders χωρίς μπερδέματα!

urlpatterns = [
    path('admin/', admin.site.urls),
]