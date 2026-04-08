from django.urls import path
from myapp.views import HomeView, CandidateView, CandidateListView, RegisterView, SuccessPageView, LoginView, LogoutView

urlpatterns = [
    path('', HomeView.as_view(), name='Home'),
    path('register/', RegisterView.as_view(), name='Register'),
    path('success/', SuccessPageView.as_view(), name='SuccessPage'),
    path('login/', LoginView.as_view(), name='Login'),
    path('logout/', LogoutView.as_view(), name='Logout'),
    path('candidates/', CandidateListView.as_view(), name='CandidateList'),
    path('candidate/<int:pk>/', CandidateView.as_view(), name='Candidate'),
]