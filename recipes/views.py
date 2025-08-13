from django.shortcuts import render
# recipes/views.py
import os
from django.shortcuts import render
from django.http import JsonResponse, HttpResponseBadRequest
from django.views.decorators.http import require_POST
import markdown2

def home(request):
    """Renders the UI where user inputs ingredients."""
    return render(request, "recipes/index.html")


@require_POST
def generate_recipes_api(request):
    """
    Accepts POST with JSON: {ingredients: "tomato, rice", diet: "vegan", max_time: 30}
    For now returns a placeholder — we'll call OpenAI in the next step.
    """
    try:
        data = request.POST or request.body
        # we'll parse JSON in next iteration; keep simple for now
        ingredients = request.POST.get("ingredients") or ""
    except Exception:
        return HttpResponseBadRequest("Invalid request")

    # placeholder response
    response = {
        "recipes_markdown": "# Placeholder\n\nAdd OpenAI call in next step."
    }
    # optionally convert markdown to HTML for the frontend
    response["recipes_html"] = markdown2.markdown(response["recipes_markdown"])
    return JsonResponse(response)

# Create your views here.
