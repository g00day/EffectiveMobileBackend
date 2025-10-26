from django.urls import path

from .views import *

urlpatterns = [
    path('register/', Register.as_view(), name="Register"),
    path('authentication/', Authentication.as_view(), name="Authentication"),
    path('account/<str:id>/', AccountData.as_view(), name="Account"),
]