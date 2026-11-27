from .roles import is_incident_administrator


def role_context(request):
    return {"is_incident_admin": is_incident_administrator(request.user)}
