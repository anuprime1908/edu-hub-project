from django.urls import path
from .views import home, ContentListView,ContentUploadView,track_view # Import specific views

urlpatterns = [
    # 1. Use the ListView as the homepage to show the PDFs
    path('', ContentListView.as_view(), name='home'),
    
    # 2. Path for the Teacher's upload (FBV version)
    path('upload/', ContentUploadView.as_view(), name='upload_content'),

    #for tracking sessions to verify if the aritcle is already visited
    path('track/<int:record_id>/', track_view, name='track_view'),
]