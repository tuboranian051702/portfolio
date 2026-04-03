from django.shortcuts import render, redirect
from django.contrib import messages
from django.http import JsonResponse
from .forms import ContactForm
from .models import Skill, Project

def home(request):
    skills = Skill.objects.all()
    projects = Project.objects.all()

    # Default skills if none in DB
    if not skills:
        skills = [
            {'name': 'Python', 'percentage': 85},
            {'name': 'Django', 'percentage': 75},
            {'name': 'HTML / CSS', 'percentage': 80},
            {'name': 'Git & GitHub', 'percentage': 78},
            {'name': 'JavaScript', 'percentage': 65},
            {'name': 'Client Communication', 'percentage': 90},
        ]

    context = {
        'skills': skills,
        'projects': projects,
        'hero': {
            'name': 'Ian Tuboran',
            'title': 'Web Developer & Python Enthusiast',
            'subtitle': 'Student @ Negros Oriental State University',
            'description': 'Passionate about building clean, functional web applications. Focused on Python, Django, and delivering real-world freelance solutions.',
        },
        'about': {
            'description': 'I am a Computer Science student at Negros Oriental State University with hands-on experience in Python development and freelance web work. I am committed to continuous learning and creating impactful digital solutions.',
            'highlights': [
                'Freelance client communication & web tasks',
                'Hands-on coding with Python and GitHub',
                'Django web development',
                'Dedicated to clean, maintainable code',
            ]
        },
        'certifications': [
            {
                'title': 'Python Fundamentals',
                'issuer': 'Online Course',
                'icon': '🐍',
            },
            {
                'title': 'Django Basics & Web Development',
                'issuer': 'Web Development Tutorials',
                'icon': '🌐',
            },
        ],
        'contact': {
            'email': 'tuboranian051702@gmail.com',
            'location': 'Negros Oriental, Philippines',
            'github': 'github.com/iantuboran',
        }
    }
    return render(request, 'portfolio/home.html', context)

def contact_submit(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
                return JsonResponse({'success': True, 'message': 'Message sent successfully!'})
            messages.success(request, 'Your message has been sent!')
            return redirect('home')
        else:
            if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
                return JsonResponse({'success': False, 'errors': form.errors})
    return redirect('home')
