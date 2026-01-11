from django.urls import path
from accounts.views import RegisterView, LoginView, RefreshTokenView

urlpatterns = [
    path("register/", RegisterView.as_view(), name="register"),
    path("login/", LoginView.as_view(),
         name="token_obtain_pair"),
    path("token/refresh/",
         RefreshTokenView.as_view(), name="token_refresh"),
]
