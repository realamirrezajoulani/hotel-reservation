from django.contrib.auth.mixins import LoginRequiredMixin
from django.http import HttpRequest, HttpResponse
from django.shortcuts import redirect
from django.views import View
from asgiref.sync import sync_to_async


from user_management.utilities.enumerables import UserRole
from .models import CustomUser


# Create your views here.
class Show(View):
    login_url = "/user_management/login/"
    redirect_field_name = "next"

    async def get(self, request: HttpRequest):
        if not request.user.is_authenticated:
            return redirect("/users/login/")

        if request.user.role == UserRole.GUEST.value:
            qs = await sync_to_async(CustomUser.objects.get)(pk=request.user.pk)

            return HttpResponse(f"{qs}")


    async def post(self, request: HttpRequest):
        pass
