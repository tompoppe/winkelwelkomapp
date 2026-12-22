from django.urls import path

from accounts import management_views as admin, views
from volunteers import views as volunteers

urlpatterns = [
    path("", views.sign_in, name="login"),
    path("register/", views.register, name="register"),
    path("logout/", views.sign_out, name="logout"),
    path("recover/", views.recovery, name="recovery"),
    path("reset/", views.reset, name="reset"),
    path("overview/", views.overview, name="overview"),
    path("access/", views.access_state, name="access"),
    path("account/", views.account, name="account"),
    path("registrations/", admin.registrations, name="registrations"),
    path("registrations/<int:pk>/", admin.registrations, name="review"),
    path("users/", admin.users, name="users"),
    path("users/<int:pk>/", admin.manage, name="manage"),
    path("users/<int:pk>/delete/", admin.remove, name="remove"),
    path("users/<int:pk>/<str:operation>/<str:role>/", admin.manage, name="role"),
    path("profile/", volunteers.profile, name="profile"),
    path("volunteers/", volunteers.directory, name="directory"),
    path("volunteers/<int:pk>/", volunteers.profile, name="other"),
    path("assist/<int:pk>/<str:section>/", volunteers.work, name="assist"),
    path("personal/<str:section>/", volunteers.work, name="personal"),
    path("planning/", volunteers.planning, name="planning"),
]
