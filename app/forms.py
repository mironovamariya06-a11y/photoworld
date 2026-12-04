from django import forms

from .models import Blog


def choices(*labels):
    """Русские подписи используются и как значения в итоговом списке."""
    return [(label, label) for label in labels]


class FeedbackForm(forms.Form):
    name = forms.CharField(
        label="Ваше имя", min_length=2, max_length=60,
        widget=forms.TextInput(attrs={"autocomplete": "given-name"}),
        help_text="От 2 до 60 символов.",
    )
    email = forms.EmailField(
        label="Электронная почта", required=False, max_length=254,
        widget=forms.EmailInput(attrs={"autocomplete": "email"}),
    )
    rating = forms.IntegerField(
        label="Как вы оцениваете материалы сайта?", min_value=1, max_value=5,
        help_text="От 1 (пока мало полезного) до 5 (очень полезно).",
    )
    navigation = forms.ChoiceField(
        label="Легко ли найти нужный раздел?",
        choices=choices("Легко", "Иногда возникают трудности", "Сложно"),
        widget=forms.RadioSelect,
    )
    section = forms.ChoiceField(
        label="Какой раздел вам понравился больше всего?",
        choices=[("", "Выберите раздел")] + choices("Главная", "О сайте", "Полезные ресурсы"),
    )
    topics = forms.MultipleChoiceField(
        label="О чём вы хотели бы читать чаще?", required=False,
        choices=choices("Пейзаж", "Портрет", "Уличная съёмка", "Макросъёмка"),
        widget=forms.CheckboxSelectMultiple,
    )
    wishes = forms.CharField(
        label="Что вы предложили бы изменить?", required=False,
        max_length=1000, help_text="До 1000 символов.",
        widget=forms.Textarea(attrs={"rows": 4}),
    )


class CommentForm(forms.Form):
    text = forms.CharField(label="Ваш комментарий", max_length=2000,
                           widget=forms.Textarea(attrs={"rows": 4}))


class BlogForm(forms.ModelForm):
    image = forms.ImageField(label="Изображение статьи")

    class Meta:
        model = Blog
        fields = ["title", "summary", "content", "image"]
        widgets = {
            "summary": forms.Textarea(attrs={"rows": 3}),
            "content": forms.Textarea(attrs={"rows": 10}),
        }
