from django.shortcuts import render
from django.http import HttpResponse
from .forms import myforms

def contact_view(request):
    if request.method == 'POST':
        form = myforms(request.POST)  # Bind form with POST data
        if form.is_valid():
            # Process the form data (e.g., save to database or send an email)
            name = form.cleaned_data['name']
            email = form.cleaned_data['email']
            content = form.cleaned_data['content']
            return HttpResponse(f"Thank you, {name}! Your message has been received.")
        else:
            # If the form is invalid, re-render with errors
            return render(request, 'captcha.html', {'form': form})
    else:
        form = myforms()  # Display an empty form for GET requests
    return render(request, 'captcha.html', {'form': form})