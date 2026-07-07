
from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import HireRequestForm


def home(request):
    return render(request, 'home.html')


def about(request):
    return render(request, 'about.html')


def skills(request):
    return render(request, 'skills.html')


def projects(request):
    return render(request, 'projects.html')


def experience(request):
    return render(request, 'experience.html')


def education(request):
    return render(request, 'education.html')


def certificates(request):
    return render(request, 'certificates.html')


def contact(request):
    return render(request, 'contact.html')

def hire_me(request):

    if request.method == "POST":

        form = HireRequestForm(request.POST)

        if form.is_valid():

            form.save()

            messages.success(
                request,
                "Thank you! Your hiring request has been submitted successfully."
            )

            return redirect("hire_me")

    else:

        form = HireRequestForm()

    return render(
        request,
        "hire_me.html",
        {
            "form": form
        }
    )