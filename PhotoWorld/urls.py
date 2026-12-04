from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.contrib.auth import views as auth_views
from django.urls import path

from app import views


admin.site.site_header = "Мир Фотографии — администрирование"
admin.site.site_title = "Административный раздел"

urlpatterns = [
    path("", views.home, name="home"),
    path("blog/", views.blog, name="blog"),
    path("blog/new/", views.new_post, name="new_post"),
    path("video/", views.video, name="video"),
    path("blog/<int:parameter>/", views.blogpost, name="blogpost"),
    path("about/", views.about, name="about"),
    path("pool/", views.pool, name="pool"),
    path("links/", views.links, name="links"),
    path("register/", views.register, name="register"),
    path("login/", auth_views.LoginView.as_view(
        template_name="app/login.html", extra_context={"title": "Вход"},
    ), name="login"),
    path("logout/", auth_views.LogoutView.as_view(http_method_names=["post", "options"]), name="logout"),
    path("admin/", admin.site.urls),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
