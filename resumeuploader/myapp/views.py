from django.shortcuts import render, redirect
from myapp.forms import ResumeForm
from myapp.models import Resume
from django.views import View
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.utils.decorators import method_decorator
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User

class RegisterView(View):
    def get(self, request):
        form = ResumeForm()
        return render(request, 'myapp/register.html', {'form': form})
    
    def post(self, request):
        form = ResumeForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('SuccessPage')
        else:
            return render(request, 'myapp/register.html', {'form': form})

class SuccessPageView(View):
    def get(self, request):
        return render(request, 'myapp/success.html')

class HomeView(View):
    def get(self, request):
        return render(request, 'myapp/home.html')

class LoginView(View):
    def get(self, request):
        return render(request, 'myapp/login.html')
    
    def post(self, request):
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        
        if user is not None:
            login(request, user)
            messages.success(request, f'Welcome {user.username}!')
            return redirect('CandidateList')
        else:
            messages.error(request, 'Invalid username or password!')
            return render(request, 'myapp/login.html')

class LogoutView(View):
    def get(self, request):
        logout(request)
        messages.success(request, 'Logged out successfully!')
        return redirect('Home')

@method_decorator(login_required(login_url='Login'), name='dispatch')
class CandidateListView(View):
    def get(self, request):
        candidates = Resume.objects.all().order_by('-id')
        total_candidates = candidates.count()
        return render(request, 'myapp/candidate_list.html', {
            'candidates': candidates,
            'total_candidates': total_candidates
        })

class CandidateView(View):
    def get(self, request, pk):
        candidate = Resume.objects.get(pk=pk)
        return render(request, 'myapp/candidate.html', {'candidate': candidate})