import markdown
from django.utils.safestring import mark_safe
from django.shortcuts import render,redirect
from django.http import Http404, HttpResponseForbidden
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin
from .models import Article
from accounts.forms import CustomUserCreationForm
from django.contrib import messages
from .forms import ArticleForm
from django.urls import reverse_lazy, reverse
from django.db.models import Q



def register(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            username = form.cleaned_data.get('username')
            messages.success(request, f'Account created for {username}!')
            return redirect('login')
    else:
        form = CustomUserCreationForm()
    return render(request, 'registration/register.html', {'form': form})

class ArticleListView(ListView):
    model = Article
    ordering = ['title']
    template_name = 'articles/list.html'
    context_object_name = 'articles'

class ArticleDetailView(DetailView):
    model = Article
    template_name = 'articles/detail.html'
    slug_url_kwarg = 'slug'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['content'] = mark_safe(markdown.markdown(self.object.content))
        context['can_delete'] = self.object.can_delete(self.request.user)
        return context

class ArticleCreateView(LoginRequiredMixin, CreateView):
    model = Article
    form_class = ArticleForm
    template_name = 'articles/form.html'
    
    def form_valid(self, form):
        form.instance.author = self.request.user
        return super().form_valid(form)

class ArticleUpdateView(LoginRequiredMixin, UpdateView):
    model = Article
    form_class = ArticleForm
    template_name = 'articles/form.html'

    def get_success_url(self):
        return reverse('article_detail', kwargs={'slug': self.object.slug})

class ArticleDeleteView(LoginRequiredMixin, DeleteView):
    model = Article
    template_name = 'articles/delete.html'

    def get_success_url(self):
        return reverse_lazy('article_list')
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['can_delete'] = self.object.can_delete(self.request.user)
        return context

    def dispatch(self, request, *args, **kwargs):
        # Let LoginRequiredMixin redirect anonymous visitors before checking ownership.
        if not request.user.is_authenticated:
            return super().dispatch(request, *args, **kwargs)

        self.object = self.get_object()
        if not self.object.can_delete(request.user):
            return HttpResponseForbidden("You don't have permission to delete this article")

        return super().dispatch(request, *args, **kwargs)
    
class ArticleSearchView(ListView):
    model = Article
    template_name = 'articles/search.html'
    
    def get_queryset(self):
        query = self.request.GET.get('q')
        return Article.objects.filter(
            Q(title__icontains=query) | Q(content__icontains=query)
        )