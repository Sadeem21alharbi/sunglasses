from django.shortcuts import render

# Create your views here.

def product_details(request):
    return render(request, 'store/product_details.html')

def home_view(request):
    return render(request, 'store/home.html')

def offers_view(request):
    return render(request, 'store/offer.html')

def faq_view(request):
    return render(request, 'store/faq.html')

def privacy_policy_view(request):
    return render(request, 'store/privacy_policy.html')

def terms_condition_view(request):
    return render(request, 'store/terms_condition.html')

def contact_view(request):
    return render(request, 'store/contact.html')