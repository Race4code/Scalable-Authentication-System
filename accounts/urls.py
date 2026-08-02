from django.urls import path
from . import views

urlpatterns = [
    path("",views.login_view, name='login'),
    path('register/',views.register, name='register'),
    path('dashboard/',views.dashboard, name='dashboard'),
    path('logout/',views.logout_view, name='logout'),
    path('test-session/',views.test_session, name='test_session'),
    path('no-session/',views.no_session, name='no_session'),
]
