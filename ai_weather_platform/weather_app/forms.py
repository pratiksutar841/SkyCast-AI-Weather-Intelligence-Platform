from django import forms

class CitySearchForm(forms.Form):
    city_name = forms.CharField(
        max_length=128,
        label='City',
        widget=forms.TextInput(
            attrs={
                'class': 'form-control',
                'placeholder': 'Enter a city name or choose from Pune, Mumbai, Delhi...'
            }
        ),
    )
