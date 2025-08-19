from django.db import models


class Category(models.Model):
    title = models.CharField(max_length=100, verbose_name='Название')
    icon = models.CharField(max_length=10000, verbose_name='Иконка')

    class Meta:
        verbose_name = 'Категория'
        verbose_name_plural = 'Категории'

    def __str__(self):
        return self.title


class Course(models.Model):
    category = models.ForeignKey(Category, on_delete=models.CASCADE, verbose_name='Категория')
    title = models.CharField(max_length=200, verbose_name='Название курса')
    description = models.TextField(verbose_name='Описание')
    photo = models.ImageField(upload_to='course_photos/', verbose_name='Фото')
    price = models.DecimalField(max_digits=6, decimal_places=2, verbose_name='Цена')
    number_of_lessons = models.IntegerField(verbose_name='Количество уроков')
    author = models.CharField(max_length=100, verbose_name='Автор')
    about_author = models.TextField(verbose_name='Об авторе')
    author_photo = models.ImageField(upload_to='author_photos/', verbose_name='Фото автора')

    class Meta:
        verbose_name = 'Курс'
        verbose_name_plural = 'Курсы'

    def __str__(self):
        return self.title


class CourseRegistration(models.Model):
    TIME_SLOTS = (
        ('09:00-12:00', '09:00-12:00'),
        ('14:00-17:00', '14:00-17:00'),
        ('19:00-21:00', '19:00-21:00'),
    )

    user = models.ForeignKey('auth.User', on_delete=models.CASCADE, verbose_name='Пользователь')
    course = models.ForeignKey(Course, on_delete=models.CASCADE, verbose_name='Курс')
    date = models.DateField(verbose_name='Дата')
    time_slot = models.CharField(max_length=11, choices=TIME_SLOTS, verbose_name='Временной слот')
    phone_number = models.CharField(max_length=15, verbose_name='Номер телефона')

    class Meta:
        verbose_name = 'Регистрация на курс'
        verbose_name_plural = 'Регистрации на курсы'

    def __str__(self):
        return f"{self.user.username} - {self.course.title}"


class TeacherFeedback(models.Model):
    course_registration = models.ForeignKey(CourseRegistration, on_delete=models.CASCADE, verbose_name='Регистрация на курс')
    notes = models.TextField(verbose_name='Заметки')
    video_link = models.URLField(verbose_name='Ссылка на видео')
    video_file = models.FileField(upload_to='feedback_videos/', verbose_name='Видеофайл')

    class Meta:
        verbose_name = 'Отзыв учителя'
        verbose_name_plural = 'Отзывы учителей'

    def __str__(self):
        return f"Отзыв - {self.course_registration.user.username}"
