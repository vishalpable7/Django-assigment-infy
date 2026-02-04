from django.db import models

class Dataset(models.Model):
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


class DataElement(models.Model):
    DATA_TYPE_CHOICES = [
        ('string', 'String'),
        ('integer', 'Integer'),
        ('boolean', 'Boolean'),
        ('date', 'Date'),
    ]

    dataset = models.ForeignKey(
        Dataset,
        related_name='data_elements',
        on_delete=models.CASCADE
    )
    name = models.CharField(max_length=100)
    data_type = models.CharField(max_length=20, choices=DATA_TYPE_CHOICES)
    is_pii = models.BooleanField(default=False)
    required = models.BooleanField(default=False)

    class Meta:
        unique_together = ('dataset', 'name')

    def __str__(self):
        return f"{self.dataset.name}.{self.name}"
