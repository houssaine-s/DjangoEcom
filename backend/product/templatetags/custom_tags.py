from django import template

register = template.Library()

@register.filter
def get_range(value):
    return range(value)

@register.filter
def get_slice(value, arg):
    start, end = map(int, arg.split(':'))
    return value[start:end]