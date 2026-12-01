from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path

admin.site.site_header = "Britannia Pub – Administration"
admin.site.site_title = "Britannia Pub"
admin.site.index_title = "Gérer le contenu du site"

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/", include("contenu.urls")),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
