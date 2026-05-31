
from collections import deque

from django.http import Http404, HttpResponse
from django.shortcuts import redirect, render
from django.utils.decorators import method_decorator
from django.views import View
from django.views.decorators.csrf import csrf_exempt


line_of_cars = {
    "change_oil": deque(),
    "inflate_tires": deque(),
    "diagnostic": deque(),
}

ticket_number = 0
current_ticket = None


class WelcomeView(View):
    def get(self, request):
        return HttpResponse("<h2>Welcome to the Hypercar Service!</h2>")


class MenuView(View):
    def get(self, request):
        return render(request, "tickets/menu.html")


class TicketView(View):
    def get(self, request, service_type):
        global ticket_number

        if service_type not in line_of_cars:
            raise Http404

        if service_type == "change_oil":
            minutes_to_wait = len(line_of_cars["change_oil"]) * 2

        elif service_type == "inflate_tires":
            minutes_to_wait = (
                len(line_of_cars["change_oil"]) * 2
                + len(line_of_cars["inflate_tires"]) * 5
            )

        else:
            minutes_to_wait = (
                len(line_of_cars["change_oil"]) * 2
                + len(line_of_cars["inflate_tires"]) * 5
                + len(line_of_cars["diagnostic"]) * 30
            )

        ticket_number += 1
        line_of_cars[service_type].append(ticket_number)

        return HttpResponse(
            f"<div>Your number is {ticket_number}</div>"
            f"<div>Please wait around {minutes_to_wait} minutes</div>"
        )


@method_decorator(csrf_exempt, name="dispatch")
class ProcessingView(View):
    def get(self, request):
        return render(request, "tickets/processing.html", {
            "change_oil": len(line_of_cars["change_oil"]),
            "inflate_tires": len(line_of_cars["inflate_tires"]),
            "diagnostic": len(line_of_cars["diagnostic"]),
        })

    def post(self, request):
        global current_ticket

        if line_of_cars["change_oil"]:
            current_ticket = line_of_cars["change_oil"].popleft()
        elif line_of_cars["inflate_tires"]:
            current_ticket = line_of_cars["inflate_tires"].popleft()
        elif line_of_cars["diagnostic"]:
            current_ticket = line_of_cars["diagnostic"].popleft()
        else:
            current_ticket = None

        return redirect("/next")


class NextView(View):
    def get(self, request):
        return render(request, "tickets/next.html", {
            "ticket": current_ticket
        })
