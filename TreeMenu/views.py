from django.shortcuts import render
from django.views.generic import ListView
from .models import Level


class LevelListView(ListView):
    model = Level
    template_name = "level_list.html"


def index(request, slug):
    obj = Level.objects.filter(slug=slug)
    return render(request, 'treemenu/index.html', {'slug': slug,
                                                   'object_list': obj})
