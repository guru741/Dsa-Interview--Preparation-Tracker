"""
URL configuration for dsa_tracker project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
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
from .views import home,demo  

from main.views import home,topics,progress,profile,dashboard,practice,leaderboard,topic_detail,code_editor,save_code,get_all_related,crash_course,register,login,logout_view

urlpatterns = [
    path('admin/', admin.site.urls),
    path("",home,name = "home"),
    path("demo/",demo,name = "demo"),
    path("profile/",profile,name = "profile"),
    path("topics/",topics,name = "topics"),
    path("dashboard/",dashboard,name = "dashboard"),
    path("progress/",progress,name = "progress"),
    
    
    path("practice/",practice,name = "practice"),
    path("leaderboard/",leaderboard,name = "leaderboard"),
    
    
    
    path("topics/",topics,name = "topics"),
    path('topics/<str:topic_name>/', topic_detail, name='topic_detail'),
        
        
        

    # path("run_code/", run_code, name="run_code"),  
    path("code_editor/<slug:slug>/", code_editor, name="code_editor"),
    path('api/save_code/', save_code, name='save_code'),
    path("get_all_related/", get_all_related, name="get_all_related"),
    path('crash-course/<int:days>/', crash_course, name='crash_course'),


    path("register/",register,name = "register"),
    path("login/",login,name = "login"),
    path("logout/",logout_view,name = "logout"),
]
