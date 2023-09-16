from django.contrib import admin

from new_products.models import NewProduct

@admin.register(NewProduct)
class NewProductAdmin(admin.ModelAdmin):
    list_display = ('new_name', 'new_price', 'new_quantity')
    fields = ('new_name', 'new_description', ('new_price', 'new_quantity'), ('new_image_main', 'new_image_addition'))
    search_fields = ('new_name',)
    ordering = ('new_name',)
