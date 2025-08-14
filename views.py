import random, string
from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponseRedirect
from .models import URL
from .forms import URLForm

def generate_code(length=6):
    chars = string.ascii_letters + string.digits
    return ''.join(random.choice(chars) for _ in range(length))

def index(request):
    form = URLForm(request.POST or None)
    short_url = None

    if request.method == 'POST' and form.is_valid():
        long_url = form.cleaned_data['long_url']
        custom = request.POST.get('custom', '').strip()

        if custom:
            if URL.objects.filter(code=custom).exists():
                form.add_error('long_url', 'Custom alias already taken')
            else:
                url_obj = URL.objects.create(code=custom, long_url=long_url)
                short_url = request.build_absolute_uri(f'/{url_obj.code}')
        else:
            code = generate_code()
            while URL.objects.filter(code=code).exists():
                code = generate_code()
            url_obj = URL.objects.create(code=code, long_url=long_url)
            short_url = request.build_absolute_uri(f'/{url_obj.code}')

    return render(request, 'shortener/index.html', {'form': form, 'short_url': short_url})

def redirect_url(request, code):
    url_obj = get_object_or_404(URL, code=code)
    url_obj.clicks += 1
    url_obj.save()
    return HttpResponseRedirect(url_obj.long_url)
