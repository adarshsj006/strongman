from django.conf import settings
from django.conf.urls.static import static
from django.urls import path

from new_app import views, cientsView

urlpatterns = [
    path("",views.home,name = "home"),
    path("registration", views.client_add, name="clientregisteration"),



]+ static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)