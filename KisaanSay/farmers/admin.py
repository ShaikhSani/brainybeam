from django.contrib import admin
from .models import FarmerEnterprise


@admin.register(FarmerEnterprise)
class FarmerEnterpriseAdmin(admin.ModelAdmin):

    list_display = (
        'name',
        'location',
        'is_approved',
    )

    list_filter = ('is_approved',)

    search_fields = ('name', 'location')
