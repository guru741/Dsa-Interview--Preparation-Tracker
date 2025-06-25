from django import template
from django.utils.text import slugify

register = template.Library()

@register.filter
def make_slug(value):
    return slugify(value)

