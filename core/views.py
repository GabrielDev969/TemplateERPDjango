from django.contrib.auth import get_user_model
from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin
from django.contrib import messages
from django.db.models import Q
from django.http import HttpResponse
from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, ListView, TemplateView, UpdateView

from accounts.forms import CustomUserChangeForm, CustomUserCreationForm

User = get_user_model()


class DashboardView(LoginRequiredMixin, TemplateView):
    template_name = 'core/dashboard.html'

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['total_users'] = User.objects.count()
        ctx['active_users'] = User.objects.filter(is_active=True).count()
        ctx['staff_users'] = User.objects.filter(is_staff=True).count()
        return ctx


class UserListView(LoginRequiredMixin, ListView):
    model = User
    template_name = 'core/user_list.html'
    context_object_name = 'users'
    paginate_by = 20

    def get_queryset(self):
        qs = super().get_queryset()
        q = self.request.GET.get('q', '').strip()
        if q:
            qs = qs.filter(
                Q(email__icontains=q)
                | Q(first_name__icontains=q)
                | Q(last_name__icontains=q)
                | Q(department__icontains=q)
            )
        return qs

    def get_template_names(self):
        if self.request.headers.get('HX-Request'):
            return ['core/partials/user_table_rows.html']
        return [self.template_name]


class UserCreateView(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    model = User
    form_class = CustomUserCreationForm
    template_name = 'core/partials/user_form_modal.html'
    permission_required = 'accounts.add_customuser'
    success_url = reverse_lazy('core:user_list')

    def form_valid(self, form):
        super().form_valid(form)
        messages.success(self.request, 'Usuário criado com sucesso.')
        if self.request.headers.get('HX-Request'):
            response = HttpResponse(status=204)
            response['HX-Redirect'] = str(self.success_url)
            return response
        from django.shortcuts import redirect
        return redirect(self.success_url)

    def form_invalid(self, form):
        if self.request.headers.get('HX-Request'):
            return self.render_to_response(self.get_context_data(form=form))
        return super().form_invalid(form)


class UserUpdateView(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    model = User
    form_class = CustomUserChangeForm
    template_name = 'core/partials/user_form_modal.html'
    permission_required = 'accounts.change_customuser'
    success_url = reverse_lazy('core:user_list')

    def form_valid(self, form):
        super().form_valid(form)
        messages.success(self.request, 'Usuário atualizado com sucesso.')
        if self.request.headers.get('HX-Request'):
            response = HttpResponse(status=204)
            response['HX-Redirect'] = str(self.success_url)
            return response
        from django.shortcuts import redirect
        return redirect(self.success_url)

    def form_invalid(self, form):
        if self.request.headers.get('HX-Request'):
            return self.render_to_response(self.get_context_data(form=form))
        return super().form_invalid(form)


class UserDeleteView(LoginRequiredMixin, PermissionRequiredMixin, DeleteView):
    model = User
    permission_required = 'accounts.delete_customuser'
    http_method_names = ['post', 'delete']

    def form_valid(self, form):
        email = self.object.email
        self.object.delete()
        messages.success(self.request, f'Usuário {email} removido.')
        if self.request.headers.get('HX-Request'):
            return HttpResponse('')
        from django.shortcuts import redirect
        return redirect(reverse_lazy('core:user_list'))
