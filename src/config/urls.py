from django.urls import path

from accounts import management_views as admin, views
from activities import views as activities
from volunteers import views as volunteers
from planning import views as planning
from reporting import views as reporting

urlpatterns = [
    # US-101, US-111, US-112 — Keep public authentication and recovery separate from authenticated
    # account management.
    path("", views.sign_in, name="login"),
    path("register/", views.register, name="register"),
    path("logout/", views.sign_out, name="logout"),
    path("recover/", views.recovery, name="recovery"),
    path("reset/", views.reset, name="reset"),
    path("overview/", views.overview, name="overview"),
    path("access/", views.access_state, name="access"),
    path("account/", views.account, name="account"),
    # US-102, US-103, US-104, US-105 — Separate registration decisions from role and deletion
    # confirmations.
    path("registrations/", admin.registrations, name="registrations"),
    path("registrations/<int:pk>/", admin.registrations, name="review"),
    path("users/", admin.users, name="users"),
    path("users/<int:pk>/", admin.manage, name="manage"),
    path("users/<int:pk>/delete/", admin.remove, name="remove"),
    path("users/<int:pk>/<str:operation>/<str:role>/", admin.manage, name="role"),
    # US-106, US-107, US-110 — Keep personal editing and read-only directory lookup on distinct
    # routes.
    path("profile/", volunteers.work, {"section": "availability"}, name="profile"),
    path("volunteers/", volunteers.directory, name="directory"),
    path("volunteers/<int:pk>/", volunteers.profile, name="other"),
    path("volunteers/coordinator/<int:pk>/", volunteers.profile,
         {"role": "Coordinator"}, name="coordinator"),
    path("volunteers/administrator/<int:pk>/", volunteers.profile,
         {"role": "Administrator"}, name="administrator"),
    # US-110, US-403 — An explicit volunteer ID distinguishes assisted work from the actor's
    # personal route.
    path("assist/<int:pk>/<str:section>/", volunteers.work, name="assist"),
    path("personal/<str:section>/", volunteers.work, name="personal"),
    # US-601, US-602 — Review and ready pages carry dates. File operations receive credentials in
    # the POST body.
    path("planning/report/", reporting.report, name="planning-report"),
    path("planning/report/ready/", reporting.ready, name="report-ready"),
    path("planning/report/file/<str:action>/", reporting.file_action, name="report-file"),
    # US-301, US-302, US-303, US-304, US-305, US-306 — Manage the scheduled occurrence and its own
    # task copies.
    path("planning/add/", activities.create, name="activity-create"),
    path("planning/<int:pk>/", activities.detail, name="activity"),
    path("planning/<int:pk>/dates/", activities.move, name="activity-move"),
    path("planning/<int:pk>/tasks/<int:task_id>/", activities.staff, name="activity-staff"),
    # US-501, US-502 — Fix the operation in the route and identify outgoing occupants by
    # volunteer ID.
    path("planning/<int:pk>/tasks/<int:task_id>/assign/", planning.edit,
         {"operation": "assign"}, name="assign"),
    path("planning/<int:pk>/tasks/<int:task_id>/<int:outgoing>/replace/", planning.edit,
         {"operation": "replace"}, name="replace-assignment"),
    path("planning/<int:pk>/tasks/<int:task_id>/<int:outgoing>/remove/", planning.edit,
         {"operation": "remove"}, name="remove-assignment"),
    # US-308 — Confirm deletion against a specific occurrence.
    path("planning/<int:pk>/delete/", activities.remove, name="activity-delete"),
    # US-307, US-503, US-504, US-505, US-603, US-604 — Select the initial tab using current
    # grants.
    path("planning/", volunteers.planning, name="planning"),
]
