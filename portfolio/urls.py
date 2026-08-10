from django.urls import path
from .views import ContactView, HealthCheckView, ResumeDownloadView

urlpatterns = [
    path('ping/', HealthCheckView.as_view(), name='health-check'),
    path('contact/', ContactView.as_view(), name='contact'),
    path('resume/', ResumeDownloadView.as_view(), name='resume-download'),
]