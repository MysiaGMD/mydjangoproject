from django import forms

class SearchForm(forms.Form):
    SORT_CHOICES = [
        ('title', 'По названию'),
        ('-title', 'По названию (обратно)'),
        ('-publication_date', 'Сначала новые'),
        ('publication_date', 'Сначала старые'),
    ]
    SEARCH_BY_CHOICES = [('title', 'Название'), ('author', 'Автор')]

    q = forms.CharField(label='Запрос', max_length=100)
    sort = forms.ChoiceField(label='Сортировка', choices=SORT_CHOICES)
    search_by = forms.ChoiceField(label='Искать по', choices=SEARCH_BY_CHOICES)
    has_image = forms.BooleanField(label='С изображением', required=False)



class FeedbackForm(forms.Form):
    name = forms.CharField(max_length=100, label="Введите ваше имя")
    email = forms.EmailField(label="Почта")
    message = forms.CharField(widget=forms.Textarea, label="Сообщение")
