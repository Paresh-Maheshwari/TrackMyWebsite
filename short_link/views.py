from django.shortcuts import render, redirect
from .forms import LinkForm
import secrets
from .models import ShortLink

def create_short_link(original_link, slug=None, user=None):
    short_link = slug or secrets.token_hex(8)
    # Generate a unique identifier using secrets.token_hex
    unique_id = secrets.token_hex(8)

    # Save the short link and unique identifier to the database, associating it with the user
    link = ShortLink(original_link=original_link, short_link=short_link)
    link.save()

    return short_link

def create_link(request):
    if request.method == 'POST':
        form = LinkForm(request.POST)
        if form.is_valid():
            original_link = form.cleaned_data['original_link']
            slug = form.cleaned_data['slug']
            short_link = create_short_link(original_link, slug, request.user)
            return render(request, 'short_link/short_link_created.html', {'short_link': short_link})
    else:
        form = LinkForm()
    return render(request, 'create_link.html', {'form': form})

def shorten_link(request):
    if request.method != 'POST':
        return render(request, 'short_link/shorten_link.html')
    original_link = request.POST.get('original_link')
    short_link = create_short_link(original_link)
    return render(request, 'short_link/short_link_created.html', {'short_link': short_link})
        
def send_location(request, unique_id):
    # Look up the short link in the database using the unique identifier
    link = ShortLink.objects.get(unique_id=unique_id)

    # Redirect to the original link
    return redirect(link.original_link)
