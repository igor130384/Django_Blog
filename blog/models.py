from django.db import models

from users.models import User


class Post(models.Model):
    title = models.CharField(max_length=200)
    content = models.TextField()
    author = models.ForeignKey(
        User,
        on_delete=models.CASCADE,  # Удаляет задачи пользователя при удалении его аккаунта
        # null=True,  # Временно разрешите NULL для существующих записей
        blank=True  #  Разрешите пустое значение в формах
    )
    published_date = models.DateTimeField(auto_now_add=True)
    created_date = models.DateTimeField(auto_now_add=True, null=True)

    def __str__(self):
        return self.title


class Comment(models.Model):
    post = models.ForeignKey(Post,
                             on_delete=models.CASCADE,
                             related_name='comments')
    # Позволяет обращаться к комментариям поста как post.comments.all()
    author = models.ForeignKey(User, on_delete=models.CASCADE)
    content = models.TextField()
    active = models.BooleanField(default=False)
    created_date = models.DateTimeField(auto_now_add=True)

    # class Meta:
    #     ordering = ['created_at']  # Сортировка по дате создания

    def __str__(self):
        return f'Комментарий от {self.author} к посту {self.post.title}'