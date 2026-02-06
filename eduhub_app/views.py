#for view decorators along side FBV (alternative to mixins)
from django.contrib.auth.decorators import user_passes_test
from django.shortcuts import render, get_object_or_404, redirect
from django.views.generic.edit import CreateView
from django.urls import reverse_lazy
from .models import ContentRecord
from django.views.generic import ListView
from .models import ContentRecord
from .forms import UploadContentRecordForm


# Create your views here.
def home(request):
    return render(request, 'homepage.html')

# Helper function
#def is_faculty(user):
#    return user.is_authenticated and user.role == 'faculty'

# 1. Protecting a Function-Based View
#@user_passes_test(is_faculty, login_url='/accounts/login/')
#def upload_content(request):
    return render(request, 'upload.html')

#list view to list the records

class ContentListView(ListView):
    model = ContentRecord
    template_name = 'homepage.html'
    context_object_name = 'records' # This is what you'll loop through in HTML


#CBV to demonstrate at the last
class ContentUploadView(CreateView):
    model = ContentRecord
    form_class = UploadContentRecordForm 
    template_name = 'upload.html'
    success_url = reverse_lazy('home')
    # Security: Automatically set the 'created_by' to the current teacher
    def form_valid(self, form):
        form.instance.created_by = self.request.user
        return super().form_valid(form)

#implementing sessions

def track_view(request, record_id):
    # 1. Get the specific record
    record = get_object_or_404(ContentRecord, id=record_id)
    
    # 2. Store the title in the session 'bubble'
    request.session['last_viewed_item'] = record.title
    
    # 3. Redirect to the actual file URL
    return redirect(record.content_pdf.url)

