from django.db import models


class CategoryTextChoices(models.TextChoices):
    MODERN = "modern"
    PORTRAIT = "portrait"
    ABSTRACTIONISM = "abstractionism"
    CUBISM = "cubism"
    SURREALISM = "surrealism"
    POP_ART = "pop art"
    IMPRESSIONISM = "impressionism"
    LANDSCAPE = "landscape"
    STILL_LIFE = "still_life"
    ROMANTICISM = "romanticism"
