from django.conf import settings
from django.db import models
from django.utils import timezone


class Blog(models.Model):
    title = models.CharField("Заголовок", max_length=200)
    summary = models.TextField("Краткое содержание")
    content = models.TextField("Полное содержание")
    image = models.ImageField("Изображение статьи", upload_to="blog/", blank=True)
    published_at = models.DateTimeField("Дата публикации", default=timezone.now)

    author = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        verbose_name="Автор",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="blog_posts",
    )

    class Meta:
        verbose_name = "статья блога"
        verbose_name_plural = "Статьи блога"
        ordering = ["-published_at", "-pk"]

    def __str__(self):
        return self.title


class Comment(models.Model):
    text = models.TextField("Комментарий", max_length=2000)
    date = models.DateTimeField("Дата добавления", auto_now_add=True)
    author = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, verbose_name="Автор")
    post = models.ForeignKey(Blog, related_name="comments", on_delete=models.CASCADE, verbose_name="Статья")

    class Meta:
        ordering = ["-date", "-pk"]
        verbose_name = "комментарий"
        verbose_name_plural = "Комментарии"

    def __str__(self):
        return self.text[:60]
