from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.urls import reverse, reverse_lazy
from django.views.generic import CreateView, DeleteView, DetailView, ListView
from .forms import IncidentForm
from .models import Incident
from .roles import is_incident_administrator

class ScopedIncidentsMixin(LoginRequiredMixin):
    def get_queryset(self):
        queryset = Incident.objects.select_related("created_by")
        if is_incident_administrator(self.request.user):
            return queryset
        # Reporters see only their own records, including on direct detail URLs.
        return queryset.filter(created_by=self.request.user)

class IncidentListView(ScopedIncidentsMixin, ListView):
    model = Incident
    template_name = "incidents/list.html"
    context_object_name = "incidents"
    paginate_by = 10

class IncidentDetailView(ScopedIncidentsMixin, DetailView):
    model = Incident
    template_name = "incidents/detail.html"
    context_object_name = "incident"

class IncidentCreateView(LoginRequiredMixin, CreateView):
    model = Incident
    form_class = IncidentForm
    template_name = "incidents/form.html"

    def form_valid(self, form):
        form.instance.created_by = self.request.user
        response = super().form_valid(form)
        messages.success(self.request, "Le signalement a bien été enregistré.")
        return response

    def get_success_url(self):
        return reverse("incidents:detail", kwargs={"pk": self.object.pk})


class IncidentDeleteView(LoginRequiredMixin, UserPassesTestMixin, DeleteView):
    model = Incident
    template_name = "incidents/confirm_delete.html"
    success_url = reverse_lazy("incidents:list")
    raise_exception = True

    def test_func(self):
        return is_incident_administrator(self.request.user)

    def form_valid(self, form):
        messages.success(self.request, f"Le signalement {self.object.reference} a été supprimé.")
        return super().form_valid(form)
