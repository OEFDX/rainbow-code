import random

from django.shortcuts import render

from .models import Colour, Noun


random.seed()

def rainbow_code(request):
    """Render a random rainbow code."""
    try:
        colour = random.choice(Colour.objects.all())
    except IndexError:
        colour = "White"

    try:
        noun = random.choice(Noun.objects.all())
    except IndexError:
        noun = "Object"

    # TODO: it's debatable whether this should be done in the template...
    codename = f"{colour} {noun}"

    return render(
        request,
        "rainbow_app/index.html",
        {"codename": codename},
    )
