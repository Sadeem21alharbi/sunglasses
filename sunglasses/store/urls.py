from django.urls import path
from . import views

app_name = 'store'

urlpatterns = [
    path('product_details/', views.product_details, name='product_details'),
    path('', views.home_view, name='home'),
    path('offers/', views.offers_view, name='offers'),
    path('faq/', views.faq_view, name='faq'),
    path('privacy_policy/', views.privacy_policy_view, name='privacy_policy'),
    path('terms_condition/', views.terms_condition_view, name='terms_condition'),
    path('contact/', views.contact_view, name='contact'),
]