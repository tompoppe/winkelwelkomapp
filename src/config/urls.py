from django.urls import path

from accounts import management_views as admin, views
from activities import views as activities
from volunteers import views as volunteers
from planning import views as planning
from reporting import views as reporting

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
    path("profile/", volunteers.work, {"section": "availability"}, name="profile"),
    path("volunteers/", volunteers.directory, name="directory"),
    path("volunteers/<int:pk>/", volunteers.profile, name="other"),
    path("volunteers/coordinator/<int:pk>/", volunteers.profile,
         {"role": "Coordinator"}, name="coordinator"),
    path("volunteers/administrator/<int:pk>/", volunteers.profile,
         {"role": "Administrator"}, name="administrator"),
    path("assist/<int:pk>/<str:section>/", volunteers.work, name="assist"),
    path("personal/<str:section>/", volunteers.work, name="personal"),
    path("planning/report/", reporting.report, name="planning-report"),
    path("planning/report/ready/", reporting.ready, name="report-ready"),
    path("planning/report/file/<str:action>/", reporting.file_action, name="report-file"),
    path("planning/add/", activities.create, name="activity-create"),
    path("planning/<int:pk>/", activities.detail, name="activity"),
    path("planning/<int:pk>/dates/", activities.move, name="activity-move"),
    path("planning/<int:pk>/tasks/<int:task_id>/", activities.staff, name="activity-staff"),
    path("planning/<int:pk>/tasks/<int:task_id>/assign/", planning.edit,
         {"operation": "assign"}, name="assign"),
    path("planning/<int:pk>/tasks/<int:task_id>/<int:outgoing>/replace/", planning.edit,
         {"operation": "replace"}, name="replace-assignment"),
    path("planning/<int:pk>/tasks/<int:task_id>/<int:outgoing>/remove/", planning.edit,
         {"operation": "remove"}, name="remove-assignment"),
    path("planning/<int:pk>/delete/", activities.remove, name="activity-delete"),
    path("planning/", volunteers.planning, name="planning"),
]
