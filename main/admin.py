from django.contrib import admin
from .models import Category, Course, CourseRegistration, TeacherFeedback

class CourseAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'price', 'number_of_lessons', 'category')
    list_filter = ('author', 'category', 'price')
    search_fields = ('title', 'description', 'author')

    class Meta:
        model = Course

class CategoryAdmin(admin.ModelAdmin):
    list_display = ('title', 'icon')
    search_fields = ('title',)

    class Meta:
        model = Category

class CourseRegistrationAdmin(admin.ModelAdmin):
    list_display = ('user', 'course', 'date', 'time_slot')
    list_filter = ('course', 'date', 'time_slot')
    search_fields = ('user__username', 'course__title', 'phone_number')

    class Meta:
        model = CourseRegistration

class TeacherFeedbackAdmin(admin.ModelAdmin):
    list_display = ('course_registration', 'video_link')
    list_filter = ('course_registration__course',)
    search_fields = ('course_registration__user__username', 'notes')

    class Meta:
        model = TeacherFeedback

# Register your models here.
admin.site.register(Category, CategoryAdmin)
admin.site.register(Course, CourseAdmin)
admin.site.register(CourseRegistration, CourseRegistrationAdmin)
admin.site.register(TeacherFeedback, TeacherFeedbackAdmin)
