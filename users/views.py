from django.contrib.auth import logout, login
from django.contrib.auth.decorators import login_required
from django.core.checks import messages

from django.utils.translation import gettext as _
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.views import LoginView
from django.contrib.messages.views import SuccessMessageMixin
from django.urls import reverse_lazy
from django.views.generic import CreateView

from users.forms import RegistrationForm
from users.models import User
from django.shortcuts import render


# class LoginUser(SuccessMessageMixin, LoginView):
#     form_class = AuthenticationForm
#     success_message = _("You are logged in")
#     next_page = reverse_lazy('index')
#     template_name = "login.html"

class RegisterView(CreateView):
    form_class = RegistrationForm
    template_name = 'registration/register.html'
    success_url = reverse_lazy('post_list')  # Куда редиректить после успеха
    def form_valid(self, form):
        user = form.save()
        login(self.request, user)  # Автоматический логин
        return super().form_valid(form)




@login_required
def users_list(request):
    users = User.objects.all()
    return render(request, 'users/users_list.html', {'users': users})






