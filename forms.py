from django import forms
from kitob.models import AuthorModel,BookModel,CategoryModel

class AuthorModelForm(forms.ModelForm):
    class Meta:
        model = AuthorModel
        fields = ['first_name', 'last_name']


class BookModelForm(forms.ModelForm):
    class Meta:
        model=BookModel
        exclude=['created_at']



class CategoryModelForm(forms.ModelForm):
    class Meta:
        model = CategoryModel
        fields = ['name']