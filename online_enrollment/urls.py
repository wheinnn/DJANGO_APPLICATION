from django.urls import path
from . import views

urlpatterns = [
    path("register/", views.register_view, name="register"),
    path("login/", views.login_view, name="login"),
    path("dashboard/", views.dashboard, name="dashboard"),
    path("add_student/", views.add_student, name="add_student"),
    path("academic_background/", views.academic_background, name="academic_background"),
    path("parent_guardian/", views.parent_guardian, name="parent_guardian"),
    path("person_to_contact/", views.person_to_contact, name="person_to_contact"),
    path("program/", views.program, name="program"),
    path("success/", views.success, name="success"),
    path("logout/", views.logout_view, name='logout'),
]
