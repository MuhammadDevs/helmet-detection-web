import os
import cv2
import uuid
from django.shortcuts import render
from django.conf import settings
from .models import load_model
from django.http import JsonResponse
# Load model once at startup
model = load_model()

def home(request):
    context = {}

    # Ensure media folder exists
    os.makedirs(settings.MEDIA_ROOT, exist_ok=True)

    if request.method == "POST":
        image = request.FILES["image"]

        filename = f"{uuid.uuid4()}.jpg"
        input_path = os.path.join(settings.MEDIA_ROOT, filename)

        # Save uploaded image
        with open(input_path, "wb+") as f:
            for chunk in image.chunks():
                f.write(chunk)

        # Run inference
        results = model(input_path, conf=0.4)

        annotated = results[0].plot()

        output_name = f"out_{filename}"
        output_path = os.path.join(settings.MEDIA_ROOT, output_name)

        cv2.imwrite(output_path, annotated)

        context["output_image"] = settings.MEDIA_URL + output_name

    return render(request, "index.html", context)


def detect_api(request):
    if request.method == "POST":
        image = request.FILES.get("image")

        if not image:
            return JsonResponse({"error": "No image provided"}, status=400)

        import os, uuid, cv2
        from django.conf import settings

        os.makedirs(settings.MEDIA_ROOT, exist_ok=True)

        filename = f"{uuid.uuid4()}.jpg"
        input_path = os.path.join(settings.MEDIA_ROOT, filename)

        with open(input_path, "wb+") as f:
            for chunk in image.chunks():
                f.write(chunk)

        results = model(input_path, conf=0.4)
        annotated = results[0].plot()

        output_name = f"out_{filename}"
        output_path = os.path.join(settings.MEDIA_ROOT, output_name)

        cv2.imwrite(output_path, annotated)

        image_url = request.build_absolute_uri(
            settings.MEDIA_URL + output_name
        )

        return JsonResponse({
            "image_url": image_url
        })
