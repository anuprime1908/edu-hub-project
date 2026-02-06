from django import forms
from .models import ContentRecord
from allauth.account.forms import SignupForm

class CustomSignupForm(SignupForm):
    role = forms.ChoiceField(choices=[('student', 'Student'), ('teacher', 'Teacher')], label="I am a...")

    def save(self, request):
        user = super().save(request)
        user.role = self.cleaned_data['role']
        user.save()
        return user


#create a model form for instance only
class UploadContentRecordForm(forms.ModelForm):
   class Meta: #Inner class
        model = ContentRecord 
        # Note: We exclude 'created_by' because we will 
        # automatically assign it to the logged-in user in the view
        fields =  ("title","course","programme","description","content_pdf")#make sure the field names are the same as the fields defined in the Article model
        widgets = {
            'description': forms.Textarea(attrs={'rows': 3}),
        }#for presentation purpose


#form class for the CBV
#class UploadContentRecordForm(forms.ModelForm):
#    class Meta:
#        model = ContentRecord
        # These are the fields the user will fill out in the browser
#        fields = ("title", "course", "programme", "description", "content_pdf")