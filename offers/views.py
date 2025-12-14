from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from .models import Offer, Category
from .forms import UserRegisterForm, OfferForm
from django.contrib import messages
from django.db.models import Q
from django.utils import timezone

def home(request):
    query = request.GET.get('q')
    category_id = request.GET.get('category')
    location_query = request.GET.get('location')

    today = timezone.now().date()
    # Show active offers on home page
    offers = Offer.objects.filter(start_date__lte=today, due_date__gte=today)

    if query:
        offers = offers.filter(Q(product_name__icontains=query) | Q(shop_name__icontains=query))
    
    if category_id:
        offers = offers.filter(category_id=category_id)
    
    if location_query:
        offers = offers.filter(location__icontains=location_query)

    offers = offers.order_by('-created_at') # Ensure ordering
    
    from django.core.paginator import Paginator
    paginator = Paginator(offers, 6) # Show 6 offers per page
    page_number = request.GET.get('page')
    # get_page() handles invalid page numbers gracefully and never raises EmptyPage
    page_obj = paginator.get_page(page_number)

    categories = Category.objects.all()
    context = {
        'offers': page_obj,
        'categories': categories,
    }
    
    if request.headers.get('x-requested-with') == 'XMLHttpRequest':
        return render(request, 'offers/partials/offer_list.html', context)
        
    return render(request, 'offers/home.html', context)

def register(request):
    if request.method == 'POST':
        form = UserRegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Registration successful!')
            return redirect('home')
    else:
        form = UserRegisterForm()
    return render(request, 'registration/register.html', {'form': form})

@login_required
def add_offer(request):
    if request.method == 'POST':
        form = OfferForm(request.POST, request.FILES)
        if form.is_valid():
            offer = form.save(commit=False)
            offer.user = request.user
            offer.save()
            messages.success(request, 'Offer added successfully!')
            return redirect('home')
    else:
        form = OfferForm()
    return render(request, 'offers/offer_form.html', {'form': form, 'title': 'Add Offer'})

@login_required
def edit_offer(request, pk):
    offer = get_object_or_404(Offer, pk=pk)
    if offer.user != request.user:
        messages.error(request, 'You are not authorized to edit this offer.')
        return redirect('home')
    
    if request.method == 'POST':
        form = OfferForm(request.POST, request.FILES, instance=offer)
        if form.is_valid():
            form.save()
            messages.success(request, 'Offer updated successfully!')
            return redirect('my_offers')
    else:
        form = OfferForm(instance=offer)
    return render(request, 'offers/offer_form.html', {'form': form, 'title': 'Edit Offer'})

@login_required
def delete_offer(request, pk):
    offer = get_object_or_404(Offer, pk=pk)
    if offer.user != request.user:
        messages.error(request, 'You are not authorized to delete this offer.')
        return redirect('home')
    
    if request.method == 'POST':
        offer.delete()
        messages.success(request, 'Offer deleted successfully!')
        return redirect('my_offers')
    
    return render(request, 'offers/offer_confirm_delete.html', {'offer': offer})

@login_required
def my_offers(request):
    offers = Offer.objects.filter(user=request.user)
    return render(request, 'offers/my_offers.html', {'offers': offers})

def how_it_works(request):
    return render(request, 'offers/how_it_works.html')

def offer_detail(request, pk):
    offer = get_object_or_404(Offer, pk=pk)
    return render(request, 'offers/offer_detail.html', {'offer': offer})

