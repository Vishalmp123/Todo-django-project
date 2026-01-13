from django import forms
from todo.models import TodoModel

class TodoForm(forms.ModelForm):
    class Meta:
        model=TodoModel
        # fields="__all__"
        exclude=["status","user"]
        widgets={
            "title":forms.TextInput(attrs={"class":"form-control"}),
            "description":forms.Textarea(attrs={"class":"form-control"}),
            "final_date":forms.DateInput(attrs={"class":"form-control"})
        }