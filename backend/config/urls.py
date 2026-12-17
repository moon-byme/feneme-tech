from django.contrib import admin
from django.urls import include, path
from django.views.generic import TemplateView
from rest_framework_simplejwt.views import TokenRefreshView

from accounts.views import DriverListView, FenemeLoginView, LogoutView
from config.views import health

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/health/", health, name="health"),
    path("api/auth/login/", FenemeLoginView.as_view(), name="login"),
    path("api/auth/refresh/", TokenRefreshView.as_view(), name="token_refresh"),
    path("api/auth/logout/", LogoutView.as_view(), name="logout"),
    path("api/drivers/", DriverListView.as_view(), name="driver-list"),
    path("api/", include("catalog.urls")),
    path("api/", include("routing.urls")),
    path("api/", include("deliveries.urls")),
    path("api/", include("weather.urls")),
    path("", TemplateView.as_view(template_name="index.html"), name="frontend"),
]
