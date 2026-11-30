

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
