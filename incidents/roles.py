ADMIN_GROUP_NAME = "Incident Administrators"


def is_incident_administrator(user):
    """Return whether this account has the app-specific administrator role."""
    if not user or not user.is_authenticated:
        return False
    return user.is_superuser or user.groups.filter(name=ADMIN_GROUP_NAME).exists()
