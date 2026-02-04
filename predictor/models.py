from django.db import models

class MaintenanceAudit(models.Model):  
    air_temp = models.FloatField()
    process_temp = models.FloatField()
    rpm = models.FloatField()
    torque = models.FloatField()
    tool_wear = models.FloatField()
    prediction = models.CharField(max_length=100)
    timestamp = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.prediction} - {self.timestamp}"