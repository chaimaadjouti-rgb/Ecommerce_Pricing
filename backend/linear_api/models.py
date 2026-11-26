
from django.db import models


class AnalysisHistory(models.Model):
    ANALYSIS_TYPES = [
        ('linear', 'Pricing Prediction'),
        ('lstm', 'Sales Forecast'),
        ('sentiment', 'Sentiment Analysis'),
    ]

    analysis_type = models.CharField(
        max_length=20,
        choices=ANALYSIS_TYPES
    )

    input_data = models.JSONField()
    result_data = models.JSONField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.analysis_type} - {self.created_at}"

