from django.shortcuts import render, get_object_or_404
from .models import Product , Feedback

def app(request):
    products = Product.objects.all()
    return render(request , 'newApp/app.html',{'products': products})
def home(request):
    return render(request, 'website/index.html')

def about(request):
    return render(request, 'website/about.html')

def contact(request):
    return render(request, 'website/contact.html')
def product_details(request,id):
    product = get_object_or_404(Product, id=id)
    return render(request, 'newApp/product_details.html', {'product': product})

def feedback_list(request):
    feedbacks = Feedback.objects.all().order_by('-id')
    return render(request, 'website/feedback_list.html', {'feedbacks': feedbacks})

def feedback(request):
    if request.method == "POST":
        print("FORM SUBMITTED")   # 👈 ADD THIS

        name = request.POST.get('name')
        email = request.POST.get('email')
        message = request.POST.get('message')

        print(name, email, message)  # 👈 ADD THIS

        Feedback.objects.create(
            name=name,
            email=email,
            message=message
        )

        return render(request, 'website/feedback.html', {'success': True})

    return render(request, 'website/feedback.html')