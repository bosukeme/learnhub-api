from django.contrib import admin
from django.urls import path, include
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView

urlpatterns = [
    path('api/<str:version>/admin/', admin.site.urls),

    path("api/<str:version>/auth/", include("accounts.urls")),
    path("api/<str:version>/", include("courses.urls")),
    path("api/<str:version>/", include("enrollments.urls")),
    path("api/<str:version>/", include("progress.urls")),
    path("api/<str:version>/", include("analytics.urls")),

    path("api/<str:version>/schema/", SpectacularAPIView.as_view(),
         name="schema"),
    path("api/<str:version>/docs/",
         SpectacularSwaggerView.as_view(url_name="schema")),
]
