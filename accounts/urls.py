from  .import views

from django.urls import path
from django.contrib.auth import views as v


urlpatterns = [
   
    path('signup/', views.signup,name='signup'),
path ("logout/", v.LogoutView.as_view(), name="logout"),

    path ("login/", v.LoginView.as_view(template_name='pages/login.html'), name="login"),
     path ("changepassword/", v.PasswordChangeView.as_view(template_name='pages/change.html'), name="change"),
      path ("done/", v.PasswordChangeDoneView.as_view(template_name='pages/done.html'), name="done"),
]
