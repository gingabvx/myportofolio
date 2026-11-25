from django.urls import path
from rest_framework.authtoken import views as authtoken_views

from main import api_views

app_name = "api"

urlpatterns = [
    path("auth/token/", authtoken_views.obtain_auth_token, name="api-token-auth"),
    path("auth/logout/", api_views.api_logout, name="api-logout"),
    # Projects
    path("projects/", api_views.project_list, name="project-list"),
    path("projects/<uuid:project_id>/", api_views.project_detail, name="project-detail"),
    path("projects/<uuid:project_id>/star/", api_views.project_star, name="project-star"),

    # Academic
    path("academic/", api_views.academic_list, name="academic-list"),
    path("academic/<uuid:academic_id>/", api_views.academic_detail, name="academic-detail"),
    path("academic/<uuid:academic_id>/star/", api_views.academic_star, name="academic-star"),
]
