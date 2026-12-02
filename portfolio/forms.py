from django import forms
from .models import BookingRequest


class BookingForm(forms.ModelForm):
    class Meta:
        model = BookingRequest
        fields = [
            'client_name', 'email', 'phone',
            'service', 'preferred_stylist',
            'preferred_date', 'preferred_time', 'notes'
        ]
        widgets = {
            'preferred_date': forms.DateInput(attrs={'type': 'date'}),
            'preferred_time': forms.TimeInput(attrs={'type': 'time'}),
            'notes': forms.Textarea(attrs={'rows': 3, 'placeholder': 'Any allergies, hair goals, or special requests?'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        base_class = (
            "w-full rounded-lg border border-stone-300 bg-white px-4 py-2.5 "
            "text-stone-800 focus:border-amber-700 focus:outline-none focus:ring-1 focus:ring-amber-700"
        )
        for field in self.fields.values():
            field.widget.attrs['class'] = base_class