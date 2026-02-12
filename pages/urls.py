from django.urls import path
from . import views
urlpatterns=[
    path("",views.about,name="about"),
    path("ceo",views.ceo,name="ceo"),
    path("md",views.md,name="md"),
    path("partners",views.partners,name="partners"),
    ]