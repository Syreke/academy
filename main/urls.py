from django.urls import path
from . import views
app_name = 'main'

urlpatterns = [
    path('index/', views.index, name='index'),
    path('register/', views.register, name='register'),
    path('my/registrations/', views.my_registrations, name='my_registrations'),
    path('courses/<int:course_id>/', views.course_detail, name='course_detail'),
]
