from django.shortcuts import render
from django.http import HttpResponse
from django import forms


class TimeForm(forms.Form):
    time = forms.CharField(label="Time", max_length=100)


def time_view(request):
    if request.method == "POST":
        form = TimeForm(request.POST)
        if form.is_valid():
            value = form.cleaned_data["time"]
            return HttpResponse(f"You entered: {value}")
    else:
        form = TimeForm()

    return render(request, "timestamp/form.html", {"form": form})
