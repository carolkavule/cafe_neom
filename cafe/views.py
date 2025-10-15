from django.contrib.admin.views.decorators import staff_member_required
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import MenuItem, Booking, Review, ContactMessage
from .forms import BookingForm, ContactForm, ReviewForm, SignupForm
from django.core.mail import send_mail
from django.template.loader import render_to_string
from django.http import HttpResponse
import json



def home(request):
    menu_items = MenuItem.objects.all()
    booking_form = BookingForm()
    contact_form = ContactForm()

    if request.method == "POST":
        if "book_submit" in request.POST:
            booking_form = BookingForm(request.POST)
            if booking_form.is_valid():
               booking = booking_form.save()
            messages.success(request, "booking-success")
            return redirect("home")
        else:
            messages.error(request, "Please correct the booking form errors.")

    elif "contact_submit" in request.POST:
            contact_form = ContactForm(request.POST)
            if contact_form.is_valid():
                contact_form.save()
                send_mail(
                    subject="Thanks for contacting Café Neom!",
                    message="Hi there! We’ve received your message and will reply soon",
                    from_email="your_email@provider.com",
                    recipient_list=[contact_form.cleaned_data["email"]],
                    fail_silently=False,
                )
                messages.success(request, "contact-success")
                return redirect("home")
            else:
                messages.error(request, "Please correct the contact form errors.")

    return render(request, "base.html", {
        "menu_items": menu_items,
        "site_title": "Cafe Neom",
        "tagline": "Best coffee in town",
        "form": booking_form,
        "contact_form": contact_form,
    })

def menu_detail(request, item_id):
    item = get_object_or_404(MenuItem, id=item_id)
    return render(request, "menu_detail.html", {"item": item})

def booking_list(request):
    bookings = Booking.objects.order_by('-created_at')
    return render(request,"booking_list.html",{"bookings": bookings})

def contact_view(request):
    form = ContactForm()
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            send_mail(
                subject="Thanks for contacting Café Neom!",
                message="Hi there! We’ve received your message and will reply soon ",
                from_email="your_email@provider.com",
                recipient_list=[form.cleaned_data["email"]],
                fail_silently=False,
            )
            messages.success(request, "contact-success")
            return redirect("contact")
    return render(request, 'contact.html', {'form': form})


def submit_review(request):
    if request.method == 'POST':
        form = ReviewForm(request.POST)
        if form.is_valid():
            review = form.save(commit=False)
            review.approved = True
            review.save()
            return redirect('review_thank_you')
    else:
        form = ReviewForm()
    return render(request, 'submit_review.html', {'form': form})

def review_thank_you(request):
    return render(request, 'review_thank_you.html')

def review_list(request):
    reviews = list(Review.objects.filter(approved=True).order_by('-created_at'))
    for r in reviews:
        try:
            r.stars = range(int(r.rating))
        except Exception:
            r.stars = range(0)
    return render(request, 'review_list.html', {'reviews': reviews})


def latest_reviews(request):
    reviews = list(Review.objects.filter(approved=True).order_by('-created_at')[:3])
 
    for r in reviews:
        try:
            r.stars = range(int(r.rating))
        except Exception:
            r.stars = range(0)

    html = render_to_string('latest_reviews_panel.html', {'reviews': reviews})
    return HttpResponse(html)



def approve_review(request, review_id):
    review = get_object_or_404(Review, id=review_id)
    review.approved = True
    review.save()
    messages.success(request, 'Review approved')
    return redirect('review_list')



def reject_review(request, review_id):
    review = get_object_or_404(Review, id=review_id)
    review.approved = False
    review.save()
    messages.success(request, 'Review rejected')
    return redirect('review_list')




def dashboard(request):
    recent_bookings = Booking.objects.order_by('-created_at')[:5]
    recent_contacts = ContactMessage.objects.order_by('-sent_at')[:5]
    recent_items = MenuItem.objects.order_by('-id')[:5]

    return render(request, 'dashboard.html', {
        'bookings': recent_bookings,
        'contacts': recent_contacts,
        'menu_items': recent_items,
    })

def signup(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            username = form.cleaned_data.get('username')
            messages.success(request, f'Account created for {username}! you are now logged in.')
            login(request, user)
            return redirect('home')
        
    else:
        form = UserCreationForm()

        return render(request, 'signup.html', {'form': form})
   


def add_to_cart(request, item_id):
    item = get_object_or_404(MenuItem, id=item_id)
    cart = request.session.get('cart', {})

    
    remove_flag = request.POST.get('_remove')

    if remove_flag:
        if str(item_id) in cart:
            cart[str(item_id)] = max(0, int(cart[str(item_id)]) - 1)
            if cart[str(item_id)] <= 0:
                del cart[str(item_id)]
    else:
        if str(item_id) in cart:
            cart[str(item_id)] = int(cart[str(item_id)]) + 1
        else:
            cart[str(item_id)] = 1

    request.session['cart'] = cart
    messages.success(request, f"{item.title} added to cart!")
    if request.headers.get('x-requested-with') == 'XMLHttpRequest' or request.META.get('HTTP_X_REQUESTED_WITH') == 'XMLHttpRequest':
        from .context import cart_count as cp
        ctx = cp(request)
        return HttpResponse(
            json.dumps({
                'cart_count': ctx.get('cart_count', 0),
                'cart_total': str(ctx.get('cart_total', 0)),
            }),
            content_type='application/json'
        )

    return redirect('menu_detail', item_id=item_id)

def cart_panel(request):
    from .context import cart_count as cp
    ctx = cp(request)
    return render(request, 'cart_panel.html', ctx)

def view_cart(request):
    cart = request.session.get('cart', {})
    items = []
    total = 0

    for item_id, quantity in cart.items():
        item = MenuItem.objects.get(id=item_id)
        item.quantity = quantity
        item.subtotal = item.price * quantity
        items.append(item)
        total += item.subtotal

    return render(request, 'cart.html', {'items': items, 'total': total})

def signup(request):
    form = SignupForm()

    return render(request, 'cafe/signup.html', {
        'form': form
    })