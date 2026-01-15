from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Subscription

@login_required
def subscribe(request):
    Subscription.objects.update_or_create(
        user=request.user,
        defaults={'plan': 'premium', 'is_active': True}
    )
    return redirect('home')
