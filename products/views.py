from itertools import product
from django.shortcuts import get_object_or_404, render,redirect
from django.urls import reverse
from django.core.paginator import Paginator, EmptyPage, PageNotAnInteger
from .models import Product,post
from .forms import ProductForm,postForm
from django.contrib.auth.decorators import login_required
from django.views.generic import View,CreateView,UpdateView
from django.utils import timezone

@login_required
def pro (request):
   print("BEFORE: is_authenticated =", request.user.is_authenticated, "user =", request.user)
   if request.method == "POST":                      # ✅ correct
        form = ProductForm(request.POST, request.FILES)  # ✅ correct
        if form.is_valid():
            form.save()
            
   else:
        form = ProductForm()   
           
   
   return render(request,'pages/index.html',{'pf':ProductForm})
# Create your views here.

def cart(request):
    queryset = Product.objects.all()
    paginator = Paginator(queryset, 1)
    page = request.GET.get('page', 1)
    try:
        pro = paginator.page(page)
    except PageNotAnInteger:
        pro = paginator.page(1)
    except EmptyPage:
        pro = paginator.page(paginator.num_pages)
    return render(request, 'pages/cart.html', {'pro': pro})
def product_posts(request, product_id): 
   product = get_object_or_404(Product, pk=product_id)
    # if FK is product = ForeignKey(Product, related_name="posts", ...)
   
   
    # if you DON'T have related_name, use: posts = product.post_set.all()

   return render(
        request,
        "pages/product_posts",                 # note the .html
        {"product": product},)
def post_detail(request, product_id, post_id):
   pass
def reply(request):
    if request.method == "POST":                      # ✅ correct
        form = postForm(request.POST, request.FILES)  # ✅ correct
        if form.is_valid():
            form.save()
            
        else:
            form = postForm()   
           
   
    return render(
        request,
        "pages/reply.html",   {'form':form},              # note the .html
        )
class post_edit(UpdateView):

    model = post
    form_class = postForm
    template_name = "pages/post_edit.html"
    def form_valid(self, form):
        obj = form.save(commit=False)
        obj.updated_by = None
        obj.updated_at = timezone.now()
        obj.save()
        return reverse("pro")
   