"""travel_pro URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/3.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from travel_app import views
from django.conf import settings
from django.conf.urls.static import static
urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.Home.as_view(),name='home'),
    path('reg', views.RegiView.as_view(),name='regi'),
    path('log', views.LogView.as_view(),name='login'),
    path('user', views.UsepageView.as_view(),name='user'),
    path('add', views.AddView.as_view(),name='add'),
    path('detail/<int:id>', views.oneview.as_view(),name='detail'),
    path('update/<int:id>', views.EditList.as_view(),name='update'),
    path('del/<int:id>', views.DelTravel.as_view(),name='del'),
    path('logout', views.Logout.as_view(),name='logout'),

]+ static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
