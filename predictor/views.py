import joblib
import os
import numpy as np
from django.shortcuts import render
from .models import MaintenanceAudit

# 1. Load the Model
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MODEL_PATH = os.path.join(BASE_DIR, 'ml_model', 'machine_model.pkl')
model = joblib.load(MODEL_PATH)

# 2. Define the View Function (MUST be named predict_view)
def predict_view(request):
    result = None
    if request.method == 'POST':
        # Get data from the form
        data = [
            float(request.POST.get('air_temp')),
            float(request.POST.get('process_temp')),
            float(request.POST.get('rpm')),
            float(request.POST.get('torque')),
            float(request.POST.get('tool_wear')),
        ]
        
        # Make Prediction
        prediction_code = model.predict([data])[0]
        result = "⚠️ FAILURE DETECTED" if prediction_code == 1 else "✅ SYSTEM HEALTHY"

        # Save to Database
        MaintenanceAudit.objects.create(
            air_temp=data[0], process_temp=data[1], rpm=data[2],
            torque=data[3], tool_wear=data[4], prediction=result
        )

    return render(request, 'index.html', {'result': result})