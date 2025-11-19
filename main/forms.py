import re
from django import forms
from django.core.exceptions import ValidationError
from .models import News


class NewsForm(forms.ModelForm):
    class Meta:
        model = News
        fields = "__all__"

    def clean_title(self):
        title = self.cleaned_data['title']
        if re.search(r'\d', title):      # ЕСЛИ title содержит цифру → ошибка
            raise ValidationError("Нельзя использовать цифры в названии!")
        return title