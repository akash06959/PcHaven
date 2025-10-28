
from django import forms
from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate
from django.contrib import messages
from .forms import CustomAuthenticationForm
from .forms import CustomUserCreationForm
from django.contrib.auth.decorators import login_required
from decimal import Decimal

from django.contrib import messages
from django.contrib.auth import update_session_auth_hash
from django.contrib.auth.forms import PasswordChangeForm
from django.contrib.auth import authenticate, login
from django.shortcuts import render, redirect
from django.contrib.auth.forms import AuthenticationForm
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login, authenticate
from django.contrib import messages
from django.shortcuts import render, redirect
 
from django.contrib.auth import logout
from django.contrib import messages
from django.shortcuts import redirect

def logout_view(request):
    logout(request)
    messages.success(request, "You have been logged out successfully.")
    return redirect('login')  # Redirect to the login page after logout


# views.py
from django.shortcuts import render
from .models import Product  # Import the Product model

def index(request):
    products = Product.objects.all()
    categories_with_images = []

    for category_id, category_label in Product.CATEGORY_CHOICES:
        # Try to find a product in the current category
        product = Product.objects.filter(category=category_id).first()
        category_image = product.image.url if product else 'img/default-category.jpg'  # Use product image or default
        
        categories_with_images.append({
            'id': category_id,
            'label': category_label,
            'image': category_image,
        })

    return render(request, 'index.html', {
        'categories': categories_with_images,
    })




from django.shortcuts import render, get_object_or_404
from .models import Product




def category_detail(request, category_id):
    # Get the category name from CATEGORY_CHOICES using category_id
    category_name = dict(Product.CATEGORY_CHOICES).get(category_id)
    
    if not category_name:
        return render(request, '404.html', {})  # Handle invalid category IDs gracefully

    # Fetch products for the selected category
    products = Product.objects.filter(category=category_id)

    return render(request, 'category_detail.html', {
        'category_name': category_name,
        'products': products,
    })




def shop(request):
    return render(request, 'shop.html')
def register(request):
    return render(request, 'register.html')
def wishlist(request):
    # Add any necessary logic for the wishlist here
    return render(request, 'wishlist.html') 

def cart(request):
    # Add any necessary logic for the cart here
    return render(request, 'cart.html')
from django.contrib.auth import login
from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import CustomAuthenticationForm
from django.shortcuts import render, redirect
from .models import Product
from .forms import ProductForm
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from django.contrib.auth import login
from django.contrib import messages
from .forms import CustomAuthenticationForm



from django.contrib.auth import login
from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import CustomAuthenticationForm

def login_view(request):
    if request.method == 'POST':
        form = CustomAuthenticationForm(request, data=request.POST)
        
        if form.is_valid():
            print("Form is valid")  # Debugging line
            user = form.get_user()

            # Check for admin credentials
            if user.username == 'admin' and request.POST.get('password') == 'admin':
                login(request, user)
                print(f"Admin {user.username} logged in")  # Debugging line
                messages.success(request, f'Welcome back, {user.username}!')
                return redirect('admin_dashboard')  # Redirect to the admin dashboard
            else:
                # Normal user login
                login(request, user)
                print(f"User {user.username} logged in")  # Debugging line
                messages.success(request, f'Welcome back, {user.username}!')
                return redirect('index')  # Redirect to the user index page

        else:
            print("Form is not valid")  # Debugging line
            messages.error(request, 'Invalid email or password.')
    else:
        form = CustomAuthenticationForm()

    return render(request, 'login.html', {'form': form})


from django.contrib.auth.models import User
from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import CustomUserCreationForm

def register_view(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        
        if form.is_valid():
            # Get cleaned data from the form
            username = form.cleaned_data['username']
            
            # Check if the username already exists
            if User.objects.filter(username=username).exists():
                messages.error(request, "This username is already taken. Please choose another one.")
                return redirect('register')  # Redirect back to registration page
            
            # Save the user if the username is unique
            form.save()
            messages.success(request, "Account created successfully!")
            return redirect('login')  # Redirect to login page
        
        else:
            messages.error(request, "Please fix the errors below.")
    
    else:
        form = CustomUserCreationForm()
    
    return render(request, 'register.html', {'form': form})


def details_view(request):
    # You can pass any context variables here if needed
    context = {
        # Example: 'product': product_instance
    }
    return render(request, 'details.html', context)
    


# views.py
from django.contrib.auth.forms import PasswordChangeForm
from django.contrib.auth import update_session_auth_hash
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .forms import UserDetailForm  # We will create this form for editing user details

@login_required
def my_account(request):
    if request.method == 'POST':
        user_form = UserDetailForm(request.POST, instance=request.user)
        password_form = PasswordChangeForm(user=request.user, data=request.POST)
        
        if user_form.is_valid():
            user_form.save()
            return redirect('my_account')  # Redirect to the same page after updating

        if password_form.is_valid():
            password_form.save()
            update_session_auth_hash(request, password_form.user)  # Keep the user logged in after password change
            return redirect('my_account')  # Redirect after password change

    else:
        user_form = UserDetailForm(instance=request.user)
        password_form = PasswordChangeForm(user=request.user)

    return render(request, 'my_account.html', {
        'user_form': user_form,
        'password_form': password_form,
    })



@login_required
def update_profile_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')

        # Update the user's profile
        user = request.user
        user.username = username
        user.email = email
        user.save()

        messages.success(request, 'Profile updated successfully!')
        return redirect('accounts')  # Redirect to the accounts page after updating

    return redirect('accounts') 


@login_required
def change_password_view(request):
    if request.method == 'POST':
        form = PasswordChangeForm(request.user, request.POST)
        if form.is_valid():
            user = form.save()
            update_session_auth_hash(request, user)  # Important!
            messages.success(request, 'Your password was successfully updated!')
            return redirect('accounts')
        else:
            messages.error(request, 'Please correct the error below.')
    else:
        form = PasswordChangeForm(request.user)

    return render(request, 'change_password.html', {'form': form}) 

def custom_pc(request):
    return render(request, 'custom_pc.html')

def forgot_password(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        # Here, you would typically add logic to handle the password reset process,
        # such as sending a password reset email to the user.
        # For now, we'll just render the same page with a success message.
        return render(request, 'forgot_password.html', {'message': 'Password reset link has been sent to your email.'})

    return render(request, 'forgot_password.html')


def checkout(request):
    if request.method == 'POST':
        # Handle the form submission here
        name = request.POST.get('name')
        email = request.POST.get('email')
        address = request.POST.get('address')
        payment_method = request.POST.get('payment')

        # You can add your logic to process the order here

        # Redirect or render a confirmation page after processing
        return render(request, 'checkout_confirmation.html', {'name': name})

    return render(request, 'checkout.html')





from django.utils import timezone

from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from .models import Product, Order  # Import necessary models

@login_required
def admin_dashboard(request):
    total_products = Product.objects.count()  # Count all products
    orders_today = Order.objects.filter(created_at__date=timezone.now().date()).count()  # Count today's orders

    context = {
        'total_products': total_products,
        'orders_today': orders_today,
    }
    return render(request, 'admin/admin.html', context)




from django.shortcuts import render, redirect
from .forms import ProductForm

def add_product(request):
    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('product_list')  # Replace with your desired success URL
    else:
        form = ProductForm()

    return render(request, 'admin/add_product.html', {'form': form})

from django.shortcuts import render
from .models import Product



def product_list(request):
    # Fetch all products
    products = Product.objects.all()

    # Create a dictionary to categorize the products by category
    categorized_products = {}
    for product in products:
        category = product.get_category_display()  # Use the get_category_display() method to get the readable category
        if category not in categorized_products:
            categorized_products[category] = []
        categorized_products[category].append(product)

    # Render the template with the categorized products
    return render(request, 'admin/product_list.html', {
        'categorized_products': categorized_products
    })


from django.shortcuts import render, get_object_or_404, redirect
from .models import Product
from .forms import ProductForm

def edit_product(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES, instance=product)
        if form.is_valid():
            form.save()
            return redirect('product_list')  # Redirect to the product listing
    else:
        form = ProductForm(instance=product)
    return render(request, 'admin/edit_product.html', {'form': form})


def delete_product(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    product.delete()
    return redirect('product_list')  # Redirect to the product listing


from django.shortcuts import render
from django.contrib.auth.models import User  # assuming you're using the built-in User model
from django.contrib import messages
from django.http import HttpResponseRedirect
from django.urls import reverse

# View to display user list
def user_list(request):
    users = User.objects.all()  # Fetching all registered users
    return render(request, 'admin/user_list.html', {'users': users})

# View to delete user
def delete_user(request, user_id):
    try:
        user = User.objects.get(id=user_id)
        user.delete()
        messages.success(request, f"User {user.username} deleted successfully.")
    except User.DoesNotExist:
        messages.error(request, "User not found.")
    return HttpResponseRedirect(reverse('user_list'))  # Redirect back to the user list page

def product_detail(request, id):
    product = get_object_or_404(Product, id=id)  # Get the product by its ID
    return render(request, 'product_detail.html', {'product': product})\
    


from django.shortcuts import render
from django.contrib.auth.decorators import login_required

@login_required
def my_account(request):
    """
    Display the 'My Account' page for logged-in users with options to edit details or change password.
    """
    return render(request, 'my_account.html')


from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .forms import UserDetailForm  # Assuming this form is defined to edit the User model fields
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .forms import UserDetailForm  # Assuming this form is defined to edit the User model fields

@login_required
def edit_account(request):
    """
    Allow the user to edit their details (first name, last name, email, etc.).
    """
    if request.method == 'POST':
        # Bind the form with the POST data and the current user instance
        form = UserDetailForm(request.POST, instance=request.user)
        if form.is_valid():
            # Save the form data to the User model
            form.save()
            # Redirect to 'my_account' view after saving
            return redirect('my_account')
    else:
        # If GET request, render the form with the current user's data
        form = UserDetailForm(instance=request.user)
    
    return render(request, 'edit_account.html', {'form': form})


from django.contrib.auth.forms import PasswordChangeForm
from django.contrib.auth import update_session_auth_hash
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required

@login_required
def change_password(request):
    """
    Handle the change password process for the user.
    """
    if request.method == 'POST':
        # Bind the POST data to the PasswordChangeForm
        form = PasswordChangeForm(user=request.user, data=request.POST)
        if form.is_valid():
            # Save the new password
            form.save()
            # Update the session to keep the user logged in after password change
            update_session_auth_hash(request, form.user)
            # Redirect to 'my_account' page after successful password change
            return redirect('my_account')
    else:
        # If it's a GET request, just render an empty form
        form = PasswordChangeForm(user=request.user)
    
    return render(request, 'change_password.html', {'form': form})

# views.py
from django.shortcuts import render
from .models import Product

def user_product_list(request):
    """
    Display a list of all products.
    """
    products = Product.objects.all()  # Retrieve all products
    return render(request, 'user_product_list.html', {'products': products})



# views.py
from django.shortcuts import get_object_or_404, render
from .models import Product

def product_detail(request, product_id):
    """
    Display detailed information about a specific product.
    """
    product = get_object_or_404(Product, id=product_id)  # Retrieve the specific product
    return render(request, 'product_detail.html', {'product': product})




from django.contrib import messages
import logging

logger = logging.getLogger(__name__)

@login_required
def update_cart_item_quantity(request, product_id):
    try:
        product = Product.objects.get(id=product_id)
    except Product.DoesNotExist:
        logger.error(f"Product with ID {product_id} not found.")
        raise Http404("Product not found.")
    
    cart, created = Cart.objects.get_or_create(user=request.user)

    try:
        cart_item = CartItem.objects.get(cart=cart, product=product)
    except CartItem.DoesNotExist:
        logger.error(f"Cart item for product {product_id} not found in user's cart.")
        raise Http404("Item not found in cart.")

    if request.method == 'POST':
        quantity = request.POST.get('quantity')

        logger.info(f"Form submitted. Quantity: {quantity}")

        if not quantity or not quantity.isdigit():
            logger.error("Invalid quantity entered: must be a valid number.")
            messages.error(request, "Please enter a valid quantity.")
            return redirect('product_detail', product_id=product.id)

        quantity = int(quantity)

        # Validate quantity and make sure it's within stock limits
        if quantity < 1 or quantity > product.stock_quantity:
            logger.error(f"Invalid quantity: {quantity} for product {product_id}. Stock limit: {product.stock_quantity}")
            messages.error(request, f"Quantity must be between 1 and {product.stock_quantity}.")
            return redirect('product_detail', product_id=product.id)

        # Update the cart item quantity
        cart_item.quantity = quantity
        cart_item.save()

        logger.info(f"Updated cart item quantity for product {product_id} to {quantity}")

        return redirect('product_detail', product_id=product.id)

    return render(request, 'product_detail.html', {
        'product': product,
        'cart_item': cart_item,
    })


from django.shortcuts import get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from .models import Cart, CartItem

from django.shortcuts import get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from .models import Cart, CartItem

@login_required
def remove_cart_item(request, item_id):
    # Get the cart item by its ID and make sure it belongs to the logged-in user
    cart_item = get_object_or_404(CartItem, id=item_id, cart__user=request.user)

    # Remove the item from the cart
    cart_item.delete()

    # Redirect back to the cart page
    return redirect('cart')  # Adjust this to your actual cart view URL name








from django.shortcuts import render, redirect, get_object_or_404
from .models import Cart, CartItem
from myApp.models import Product  # Replace with your actual Product model
from django.contrib.auth.decorators import login_required

@login_required
def add_to_cart(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    cart, created = Cart.objects.get_or_create(user=request.user)

    # Check if the item is already in the cart
    cart_item, created = CartItem.objects.get_or_create(cart=cart, product=product)

    # Increment the quantity if the item is already in the cart
    if not created:
        cart_item.quantity += 1
        cart_item.save()

    return redirect('cart')  # Redirect to the cart page

from django.shortcuts import render
from .models import Cart

from django.shortcuts import render
from .models import Cart

from django.shortcuts import render

@login_required
def user_cart(request):
    # Fetch the user's cart from the database, not from the session
    cart = Cart.objects.get(user=request.user)

    total_price = 0  # Initialize total price

    # Loop through cart items to calculate total price
    cart_items = cart.items.all()  # Get related cart items from the database
    for item in cart_items:
        item_total = item.get_total_price()
        total_price += item_total  # Add item total to the grand total

    return render(request, 'user_cart.html', {'cart': cart, 'cart_items': cart_items, 'total_price': total_price})



from django.shortcuts import render, redirect
from .models import Order, Cart

def checkout(request):
    cart = Cart.objects.get(user=request.user)
    
    if request.method == 'POST':
        payment_method = request.POST.get('payment_method')
        if payment_method:
            # Here, ensure that total_price is a Decimal
            order = Order.objects.create(
                user=request.user,
                total_price=Decimal(cart.total_price()),  # Ensure it's a Decimal
                payment_method=payment_method
            )
            cart.items.all().delete()  # Remove all items from the cart
            return redirect('payment_success')
    
    return render(request, 'checkout.html', {'cart': cart})



def payment_success(request):
    return render(request, 'payment_success.html')

def view_orders(request):
    orders = Order.objects.filter(user=request.user)
    return render(request, 'view_orders.html', {'orders': orders})

def order_detail(request, order_id):
    order = Order.objects.get(id=order_id)
    return render(request, 'order_detail.html', {'order': order})



from django.shortcuts import render, get_object_or_404
from .models import Order

def view_orders(request):
    orders = Order.objects.filter(user=request.user)  # Get orders for the logged-in user
    return render(request, 'view_orders.html', {'orders': orders})

def order_detail(request, order_id):
    order = get_object_or_404(Order, id=order_id)  # Get the specific order by ID
    return render(request, 'order_details.html', {'order': order})

from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.http import Http404
from .models import Order

from django.shortcuts import render
from django.http import Http404
from .models import Order
from django.shortcuts import render, get_object_or_404, redirect
from django.http import Http404
from .models import Order
from django.contrib.auth.decorators import login_required

@login_required
def manage_orders(request):
    
    # Fetch all orders to display
    orders = Order.objects.all()
    return render(request, 'admin/manage_orders.html', {'orders': orders})

@login_required
def approve_order(request, order_id):
    

    # Get the order object
    order = get_object_or_404(Order, id=order_id)
    order.status = 'Approved'  # Change the status to 'Approved'
    order.save()
    
    # Redirect back to the manage orders page
    return redirect('manage_orders')  # Make sure you have 'manage_orders' in your URLs mapping

# views.py
from django.shortcuts import render
from .models import Order

def my_orders(request):
    # Check if the user is authenticated
    if request.user.is_authenticated:
        # Retrieve orders related to the logged-in user
        orders = Order.objects.filter(user=request.user)
    else:
        orders = []
    
    # Render the 'my_orders.html' template with the orders context
    return render(request, 'my_orders.html', {'orders': orders})

@login_required
def account_view(request):
    """
    Renders the account page for logged-in users.
    """
    return render(request, 'account.html', {'username': request.user.username})

def custom_pc(request):
 return render(request, 'custom_pc.html')


