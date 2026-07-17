from django.shortcuts import render
from django.urls import reverse_lazy
from django.views.generic import CreateView, TemplateView

from .forms import PostSubmissionForm
from .models import Post, Legislation
from django.db.models import Q

class Home(TemplateView):
    template_name = 'index.html'

class Resources(TemplateView):
    template_name = 'resources.html'

def search_feature(request):
    if request.method == 'POST':
        # Retrieve the search query entered by the user
        search_query = request.POST['search_query']
        lookups = Q(state__icontains=search_query)| Q(city__icontains=search_query) |Q(zipcode__icontains=search_query)
        # Filter your model by the search query
        posts = Post.objects.filter(lookups).distinct()
        return render(request, 'resources.html', {'query':search_query, 'posts':posts})
    else:
        return render(request, 'resources.html',{})


class Advocacy(TemplateView):
    template_name= 'advocacy.html'

def state(request, state):
    leg = Legislation.objects.filter(state=state)
    return render(request, 'state.html', {'leg': leg, 'state': state})


class Submit(CreateView):
    model = Post
    form_class = PostSubmissionForm
    template_name = 'submit-resources.html'
    success_url = reverse_lazy('submit-success')

    def form_valid(self, form):
        # New submissions come in as drafts pending review before they're
        # shown in the public resource directory.
        form.instance.status = 0
        return super().form_valid(form)


class SubmitSuccess(TemplateView):
    template_name = 'submit-success.html'


class About(TemplateView):
    template_name= 'about.html'
