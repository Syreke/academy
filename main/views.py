from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, authenticate
from .forms import RegistrationForm, CourseRegistrationForm
from .models import Category, Course, CourseRegistration, TeacherFeedback

from django.db.models import Count

def register(request):
    if request.method == 'POST':
        form = RegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('main:index')
    else:
        form = RegistrationForm()
    return render(request, 'registration/register.html', {'form': form})

def index(request):
    categories = Category.objects.annotate(num_courses=Count('course'))
    courses = Course.objects.all()
    if request.method == 'POST':
        form = CourseRegistrationForm(request.POST)
        print(form.non_field_errors, 'trs.....................')
        if not form.is_valid():
            print(form.errors)  # Выводит все ошибки формы
        else:
            form_obj = form.save(commit=False)
            form_obj.user = request.user
            form_obj.save()
        return redirect('main:my_registrations')
    else:
        form = CourseRegistrationForm()
    return render(request, 'index.html', {'categories': categories, 'courses': courses, 'form': form})


def my_registrations(request):
    if not request.user.is_authenticated:
        # Перенаправляем на страницу входа, если пользователь не аутентифицирован
        return redirect('login')
    registrations = CourseRegistration.objects.filter(user=request.user)
    return render(request, 'my_registrations.html', {'registrations': registrations})

def course_detail(request, course_id):
    course = get_object_or_404(Course, pk=course_id)
    registrations = CourseRegistration.objects.filter(course=course).select_related('user')
    feedbacks = TeacherFeedback.objects.filter(course_registration__in=registrations).select_related('course_registration')

    feedback_map = {feedback.course_registration.id: feedback for feedback in feedbacks}

    registration_details = []
    for registration in registrations:
        feedback = feedback_map.get(registration.id)
        registration_details.append({
            'registration': registration,
            'feedback': feedback
        })

    return render(request, 'course_detail.html', {
        'course': course,
        'registration_details': registration_details
    })
