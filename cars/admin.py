
from django.contrib import admin
from .models import BankLoan

@admin.register(BankLoan)
class BankLoanAdmin(admin.ModelAdmin):
    list_display = (
        'customer_name',
        'loan_type',
        'loan_amount',
        'interest_rate',
        'loan_duration',
        'loan_status',
    )
