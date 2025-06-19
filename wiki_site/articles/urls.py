from django.urls import path
from .views import (    ArticleListView,    ArticleDetailView,
    ArticleCreateView,    ArticleUpdateView,
    ArticleDeleteView,    ArticleSearchView
)

urlpatterns = [
    path('', ArticleListView.as_view(), name='article_list'),
    path('search/', ArticleSearchView.as_view(), name='article_search'),
    path('create/', ArticleCreateView.as_view(), name='article_create'),
    
    # More specific patterns first
    path('edit/<slug:slug>/', ArticleUpdateView.as_view(), name='article_update'),
    path('delete/<slug:slug>/', ArticleDeleteView.as_view(), name='article_delete'),
    
    # Article detail last
    path('<slug:slug>/', ArticleDetailView.as_view(), name='article_detail'),
]