from django.contrib import admin
from django.urls import path
from ninja import NinjaAPI
from crypto.api import router as crypto_router

api = NinjaAPI()
api.add_router("/", crypto_router) 

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/", api.urls),        
]