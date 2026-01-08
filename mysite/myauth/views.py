from django.contrib.auth.forms import UserCreationForm
from django.http import HttpRequest, HttpResponse
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.views import LoginView,LogoutView
from django.urls import reverse_lazy
from django.views.generic import TemplateView, CreateView, UpdateView, ListView, DetailView
from .models import Profile
from django.contrib.auth.models import Permission, User
from .models import Profile
from .forms import ProfileForm
from django.core.exceptions import PermissionDenied
from django.contrib.auth.mixins import LoginRequiredMixin



class AboutMeView(TemplateView):
    template_name = 'myauth/about-me.html'


class RegisterView(CreateView):
    form_class = UserCreationForm
    template_name = 'myauth/register.html'
    success_url = reverse_lazy('auth:about-me')

    def form_valid(self, form):
        response = super().form_valid(form)
        Profile.objects.create(user=self.object)
        username = form.cleaned_data.get('username')
        password = form.cleaned_data.get('password1')
        user = authenticate(self.request, username=username, password=password)
        permission_1 = Permission.objects.get(
            codename="add_product",
            content_type__app_label="shopapp",
            content_type__model="product"
        )
        permission_2 = Permission.objects.get(
            codename="view_product",
            content_type__app_label="shopapp",
            content_type__model="product"
        )
        user.user_permissions.add(permission_1)
        user.user_permissions.add(permission_2)
        login(self.request, user=user)
        return response


class ProfileUpdateView(LoginRequiredMixin, UpdateView):
    model = Profile
    form_class = ProfileForm
    template_name = 'myauth/about-me.html'
    success_url = reverse_lazy('auth:about-me')

    def get_object(self, queryset=None):
        return self.request.user.profile

    def dispatch(self, request, *args, **kwargs):
        profile = self.get_object()

        # Проверка прав доступа
        if not (request.user.is_staff or request.user == profile.user):
            raise PermissionDenied("You cannot edit this profile.")

        return super().dispatch(request, *args, **kwargs)

# def login_view(request: HttpRequest):
#     # Если пользователь уже авторизован — перенаправляем сразу
#     if request.user.is_authenticated:
#         return redirect('/admin/')
#
#     # Обработка GET-запроса — просто отображаем форму
#     if request.method == "GET":
#         return render(request, "myauth/login.html")
#
#     # Обработка POST-запроса (попытка входа)
#     username = request.POST.get("username")
#     password = request.POST.get("password")
#
#     # Проверяем учетные данные
#     user = authenticate(request, username=username, password=password)
#
#     if user is not None:
#         login(request, user)
#         return redirect('/admin/')
#     else:
#         # Возврат формы с сообщением об ошибке
#         context = {"error": "Invalid username or password. Please try again."}
#         return render(request, "myauth/login.html", context)



class UserListView(ListView):
    model = User
    template_name = 'myauth/user_list.html'
    context_object_name = 'users'


class UserDetailView(DetailView):
    model = User
    template_name = 'myauth/user_detail.html'
    context_object_name = 'user_obj'


def set_cookie_view(request: HttpRequest) -> HttpResponse:
    response = HttpResponse("Cookie has been set.")
    response.set_cookie("fizz", "buzz", max_age=3600)
    return response


def get_cookie_view(request: HttpRequest) -> HttpResponse:
    value = request.COOKIES.get("fizz", "default value")
    return HttpResponse(f"Cookie value: {value!r}")


# --- Session views ---

def set_session_view(request: HttpRequest) -> HttpResponse:
    request.session["foobar"] = "spam and eggs"
    return HttpResponse("Session value has been set.")


def get_session_view(request: HttpRequest) -> HttpResponse:
    value = request.session.get("foobar", "default")
    return HttpResponse(f"Session value: {value!r}")


class MyLogOutView(LogoutView):
    next_page = reverse_lazy("auth:login")


# def logout_view(request: HttpRequest) -> HttpResponse:
#     logout(request)
#     return redirect(reverse("myauth:login"))

