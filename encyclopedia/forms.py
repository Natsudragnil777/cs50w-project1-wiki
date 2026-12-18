from django import forms

class NewPageForm(forms.Form):
    title = forms.CharField(label="Title", max_length=100)
    content = forms.CharField(label="Markdown content", widget=forms.Textarea)

class EditPageForm(forms.Form):
    content = forms.CharField(label="Markdown content", widget=forms.Textarea)
