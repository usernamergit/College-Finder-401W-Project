from django import forms

class CollegeCompareForm(forms.Form):
    year = forms.ChoiceField(label='Academic year', required=False)

    def __init__(self,*args,years,**kwargs):
        super().__init__(*args,**kwargs)
        self.fields['year'].choices = [('', 'Latest available year')] + [
            (y, y) for y in years
        ]
