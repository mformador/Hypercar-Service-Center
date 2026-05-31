
from django.contrib import admin
from django.urls import path
from django.views.generic import RedirectView

from tickets.views import MenuView, NextView, ProcessingView, TicketView, WelcomeView


urlpatterns = [
    path("admin/", admin.site.urls),

    path("welcome", WelcomeView.as_view()),
    path("welcome/", WelcomeView.as_view()),

    path("menu", MenuView.as_view()),
    path("menu/", MenuView.as_view()),

    path("get_ticket/change_oil", TicketView.as_view(), {"service_type": "change_oil"}),
    path("get_ticket/change_oil/", TicketView.as_view(), {"service_type": "change_oil"}),

    path("get_ticket/inflate_tires", TicketView.as_view(), {"service_type": "inflate_tires"}),
    path("get_ticket/inflate_tires/", TicketView.as_view(), {"service_type": "inflate_tires"}),

    path("get_ticket/diagnostic", TicketView.as_view(), {"service_type": "diagnostic"}),
    path("get_ticket/diagnostic/", TicketView.as_view(), {"service_type": "diagnostic"}),

    path("processing", ProcessingView.as_view()),
    path("processing/", RedirectView.as_view(url="/processing")),

    path("next", NextView.as_view()),
    path("next/", RedirectView.as_view(url="/next")),
]
