from django.contrib import admin

from new_products.models import NewProduct

@admin.register(NewProduct)
class NewProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'price', 'quantity')
    fields = ('name', 'description', ('price', 'quantity'), ('image_main', 'image_addition'))
    search_fields = ('name',)
    ordering = ('name',)
