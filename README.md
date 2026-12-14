# Ex02 Django ORM Web Application
# Date: 06/10/2026
## Reference no.: 26016005
# AIM
To develop a Django application to store and retrieve data from a bank loan database using Object Relational Mapping(ORM).

# DESIGN STEPS
## STEP 1:
Clone the problem from GitHub

## STEP 2:
Create a new app in Django project

## STEP 3:
Enter the code for admin.py and models.py

## STEP 4:
Execute Django admin and create details for 10 cars

# PROGRAM
```
admin.py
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
 models.py
from django.db import models

class BankLoan(models.Model):
    customer_name = models.CharField(max_length=100)
    loan_type = models.CharField(max_length=50)
    loan_amount = models.DecimalField(max_digits=12, decimal_places=2)
    interest_rate = models.FloatField()
    loan_duration = models.IntegerField()
    loan_status = models.CharField(max_length=30)

    def __str__(self):
        return self.customer_name
```
# OUTPUT
  <img width="1907" height="972" alt="Screenshot 2026-11-30 184152" src="https://github.com/user-attachments/assets/3431eb8b-cb4d-4151-8c53-6f42128f85b8" />


# RESULT
Thus the program for creating a database using ORM hass been executed successfully
