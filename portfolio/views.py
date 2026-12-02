from django.shortcuts import render, redirect
from django.contrib import messages
from .models import ServiceCategory, Service, Stylist, PortfolioItem, Testimonial
from .forms import BookingForm


def home(request):
    if request.method == 'POST':
        form = BookingForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Thank you! Your appointment request has been received. We'll confirm shortly.")
            return redirect('home')
    else:
        form = BookingForm()

    context = {
        'featured_services': Service.objects.filter(is_featured=True)[:6],
        'portfolio_items': PortfolioItem.objects.all()[:6],
        'stylists': Stylist.objects.all(),
        'testimonials': Testimonial.objects.all()[:3],
        'form': form,
    }
    return render(request, 'portfolio/home.html', context)


def services_list(request):
    categories = ServiceCategory.objects.prefetch_related('services').all()
    return render(request, 'portfolio/services.html', {'categories': categories})


def gallery(request):
    category_slug = request.GET.get('category')
    categories = ServiceCategory.objects.all()
    items = PortfolioItem.objects.all()

    if category_slug:
        items = items.filter(category__slug=category_slug)

    return render(request, 'portfolio/gallery.html', {
        'categories': categories,
        'items': items,
        'active_category': category_slug,
    })