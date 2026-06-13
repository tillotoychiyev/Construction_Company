from django.contrib import admin
from .models import Building, Comment, ConstructionCompany

admin.site.register([Building, Comment, ConstructionCompany])