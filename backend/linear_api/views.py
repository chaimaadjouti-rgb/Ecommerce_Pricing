
import joblib
import numpy as np

from pathlib import Path
from django.conf import settings
from rest_framework.decorators import api_view
from rest_framework.response import Response
import json
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .models import AnalysisHistory

# Chemin vers le modèle entraîné
MODEL_PATH = (
    Path(settings.BASE_DIR).parent
    / "models"
    / "linear_regression"
    / "linear_model.pkl"
)

# Charger le modèle une seule fois
model = joblib.load(MODEL_PATH)


@api_view(["POST"])
def predict_quantity(request):
    try:
        price = float(request.data.get("UnitPrice"))

        if not np.isfinite(price) or price <= 0:
            return Response(
                {"error": "Le prix doit être un nombre positif."},
                status=400
            )

        prediction = model.predict(
            np.array([[price]])
        )[0]

        return Response({
            "UnitPrice": price,
            "predicted_quantity": round(float(prediction), 2)
        })

    except (TypeError, ValueError):
        return Response(
            {"error": "Veuillez fournir un prix numérique valide."},
            status=400
        )

@csrf_exempt
def save_history(request):
    if request.method != 'POST':
        return JsonResponse(
            {'error': 'POST method required'},
            status=405
        )

    try:
        data = json.loads(request.body)

        analysis_type = data.get('analysis_type')
        input_data = data.get('input_data')
        result_data = data.get('result_data')

        allowed_types = ['linear', 'lstm', 'sentiment']

        if analysis_type not in allowed_types:
            return JsonResponse(
                {'error': 'Invalid analysis type'},
                status=400
            )

        if not isinstance(input_data, dict) or not isinstance(result_data, dict):
            return JsonResponse(
                {'error': 'Input and result data must be objects'},
                status=400
            )

        history = AnalysisHistory.objects.create(
            analysis_type=analysis_type,
            input_data=input_data,
            result_data=result_data
        )

        return JsonResponse({
            'message': 'Analysis saved successfully',
            'id': history.id
        }, status=201)

    except (json.JSONDecodeError, TypeError):
        return JsonResponse(
            {'error': 'Invalid JSON'},
            status=400
        )


def get_history(request):
    if request.method != 'GET':
        return JsonResponse(
            {'error': 'GET method required'},
            status=405
        )

    analyses = AnalysisHistory.objects.all().order_by('-created_at')

    results = [
        {
            'id': item.id,
            'analysis_type': item.analysis_type,
            'input_data': item.input_data,
            'result_data': item.result_data,
            'created_at': item.created_at.isoformat()
        }
        for item in analyses
    ]

    return JsonResponse({'history': results})

