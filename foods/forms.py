from django import forms
from .models import Food


class FoodForm(forms.ModelForm):

    class Meta:
        model = Food

        fields = [
            'name',
            'category',
            'description',
            'price',
            'food_type',
            'availability',
        ]

        widgets = {
            'description': forms.Textarea(
                attrs={'rows': 4}
            ),
        }