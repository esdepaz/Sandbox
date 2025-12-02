from django import forms
from .models import Article

class ArticleForm(forms.ModelForm):
    class Meta:
        model = Article
        fields = ['titulo', 'contenido', 'autor', 'imagen']
        widgets = {
            'titulo': forms.TextInput(attrs={'class': 'input'}),
            'contenido': forms.Textarea(attrs={'class': 'textarea'}),
            'autor': forms.TextInput(attrs={'class': 'input'}),
            #'imagen': forms.ClearableFileInput(attrs={'class': 'file-input'}),
            
        }
            