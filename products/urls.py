from  .import views

from django.urls import path


urlpatterns = [
   
    path('home', views.pro,name='pro'),
    path('', views.cart,name='car'),
    path('reply', views.reply,name='reply'),
    path("products/<int:product_id>/posts/", views.product_posts, name="product_posts"),
    path("posts/<int:pk>/post_edit/", views.post_edit.as_view(), name="post_edit"),
        
]