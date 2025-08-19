from django.urls import path
from . import views

urlpatterns = [
    # Categories
    path('categories/', views.CategoryListView.as_view(), name='category-list'),
    
    # Discussions
    path('discussions/', views.DiscussionListView.as_view(), name='discussion-list'),
    path('discussions/<int:pk>/', views.DiscussionDetailView.as_view(), name='discussion-detail'),
    path('discussions/recent/', views.recent_discussions_view, name='recent-discussions'),
    
    # Replies
    path('discussions/<int:discussion_id>/replies/', views.ReplyListCreateView.as_view(), name='reply-list-create'),
    path('replies/<int:pk>/', views.ReplyDetailView.as_view(), name='reply-detail'),
    
    # User profiles
    path('users/<int:user_id>/profile/', views.user_profile_view, name='user-profile'),
]
