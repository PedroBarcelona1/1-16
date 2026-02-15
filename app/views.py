from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Product
from .forms import UploadProduct

@login_required(login_url="/users/login/")
def app_home(request):
    return render(request, 'app/home.html')
    

@login_required(login_url="/users/login/")
def products_list(request):
    product_list = Product.objects.all()[:20]
    if request.method == 'POST':
        form = UploadProduct(request.POST, request.FILES)
        if form.is_valid():
            new_product = form.save(commit=False)
            new_product.user = request.user
            new_product.save()
            return redirect('app:products_list')  
    else:
        form = UploadProduct()
    return render(request, 'products.html', {'form': form, 'product_list': product_list})
