from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.views import redirect_to_login
from django.shortcuts import get_object_or_404, redirect, render

from .forms import BlogForm, CommentForm, FeedbackForm
from .models import Blog, Comment


def home(request):
    return render(request, "app/index.html", {"title": "Главная"})


def about(request):
    return render(request, "app/about.html", {"title": "О сайте"})


def links(request):
    return render(request, "app/links.html", {"title": "Полезные ресурсы"})


def pool(request):
    form = FeedbackForm(request.POST) if request.method == "POST" else FeedbackForm()
    context = {"title": "Обратная связь", "form": form}

    if request.method == "POST" and form.is_valid():
        answers = form.cleaned_data
        data = {
            "Имя": answers["name"],
            "Электронная почта": answers["email"] or "Не указана",
            "Оценка материалов": f'{answers["rating"]} из 5',
            "Удобство навигации": answers["navigation"],
            "Любимый раздел": answers["section"],
            "Интересующие темы": ", ".join(answers["topics"]) or "Не выбраны",
            "Пожелания": answers["wishes"] or "Не указаны",
        }
        context.update(form=None, data=data, name=answers["name"])

    return render(request, "app/pool.html", context)


def register(request):
    if request.user.is_authenticated:
        return redirect("home")

    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Регистрация завершена. Войдите с новым именем пользователя.")
            return redirect("login")
    else:
        form = UserCreationForm()

    return render(request, "app/register.html", {"title": "Регистрация", "form": form})


def blog(request):
    return render(request, "app/blog.html", {"title": "Блог", "posts": Blog.objects.all()})


def blogpost(request, parameter):
    post = get_object_or_404(Blog.objects.select_related("author"), pk=parameter)
    if request.method == "POST":
        if not request.user.is_authenticated:
            return redirect_to_login(request.path)
        form = CommentForm(request.POST)
        if form.is_valid():
            Comment.objects.create(post=post, author=request.user, text=form.cleaned_data["text"])
            return redirect("blogpost", parameter=post.pk)
    else:
        form = CommentForm()
    return render(request, "app/blogpost.html", {
        "title": post.title, "post": post, "form": form,
        "comments": post.comments.select_related("author"),
    })


@login_required
def new_post(request):
    if not (request.user.is_staff and request.user.has_perm("app.add_blog")):
        raise PermissionDenied
    if request.method == "POST":
        form = BlogForm(request.POST, request.FILES)
        if form.is_valid():
            post = form.save(commit=False)
            post.author = request.user
            post.save()
            return redirect("blog")
    else:
        form = BlogForm()
    return render(request, "app/new_post.html", {"title": "Добавить статью", "form": form})


def video(request):
    return render(request, "app/video.html", {"title": "Видео"})
