
from django import template



register = template.Library()

@register.simple_tag
def zarb(a,b):
    return a*b

@register.filter
def filtering(value):
    if value and len(value) > 100:
        return value[:100] + '...'
    return value