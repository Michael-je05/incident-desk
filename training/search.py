"""Incident search for the local exercise, rewritten with the Django ORM.

The original version built the SQL text by inserting the search term directly into
the WHERE clause, so a quote in the search box could close the LIKE value and add
conditions such as OR 1=1. The ORM sends the search term as a bound parameter, so it
is always treated as data and never as SQL. The owner filter is applied first and
cannot be bypassed by the search term.
"""
from incidents.models import Incident

MAX_RESULTS = 20


def search_incidents(user_id, query):
    incidents = (
        Incident.objects.filter(created_by_id=user_id, title__icontains=query)
        .order_by("-created_at")
        .values("id", "title", "description")[:MAX_RESULTS]
    )
    return list(incidents)
