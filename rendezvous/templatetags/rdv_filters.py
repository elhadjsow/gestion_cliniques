from django import template
from datetime import timedelta

register = template.Library()


@register.filter
def divide(value, arg):
    """
    Divides the value by the argument.
    Returns 0 if division by zero would occur.
    """
    try:
        return float(value) / float(arg)
    except (ValueError, ZeroDivisionError):
        return 0


@register.filter
def add_days(value, days):
    """
    Adds a number of days to a date.
    """
    try:
        return value + timedelta(days=int(days))
    except (ValueError, TypeError):
        return value


@register.filter
def add_minutes(value, minutes):
    """
    Adds a number of minutes to a date/time.
    """
    try:
        return value + timedelta(minutes=int(minutes))
    except (ValueError, TypeError):
        return value


@register.filter
def subtract(value, arg):
    """
    Subtracts arg from value.
    """
    try:
        return float(value) - float(arg)
    except (ValueError, TypeError):
        return value


@register.filter
def multiply(value, arg):
    """
    Multiplies the value by the argument.
    """
    try:
        return float(value) * float(arg)
    except (ValueError, TypeError):
        return value
