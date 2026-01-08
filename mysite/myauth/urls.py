from django.urls import path
from django.contrib.auth.views import LoginView
from .views import MyLogOutView, get_session_view, get_cookie_view, set_session_view, set_cookie_view, AboutMeView, RegisterView, UserListView, UserDetailView


app_name = 'auth'

urlpatterns= [
    path("login/", LoginView.as_view(template_name="myauth/login.html", redirect_authenticated_user=True), name="login"),
    path("logout/", MyLogOutView.as_view(), name="logout"),
    path("cookie/set/", set_cookie_view, name="cookie-set"),
    path("cookie/get/", get_cookie_view, name="cookie-get"),
    path("session/set/", set_session_view, name="session-set"),
    path("session/get/", get_session_view, name="session-get"),
    path("about-me", AboutMeView.as_view(), name='about-me'),
    path('register', RegisterView.as_view(), name='register'),
    path('users/', UserListView.as_view(), name='user-list'),
    path('users/<int:pk>/', UserDetailView.as_view(), name='user-detail'),
]