from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from accounts import views as acc_views

urlpatterns = [
    path('admin/', admin.site.urls),

    # LOGIN (ROOT PAGE)
    path('', acc_views.login_view, name='login'),

    # APPS
    path('jobs/', include('jobs.urls')),
    path('accounts/', include('accounts.urls')),
]

# MEDIA FILES
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)