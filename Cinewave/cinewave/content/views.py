from django.shortcuts import render
from .models import Movie

def home(request):
    movies = Movie.objects.all().order_by('-created_at')
    return render(request, 'content/home.html', {'movies': movies})

from django.shortcuts import get_object_or_404

def movie_detail(request, id):
    movie = get_object_or_404(Movie, id=id)
    return render(request, 'content/movie_detail.html', {'movie': movie})

from subscriptions.models import Subscription

def movie_detail(request, id):
    movie = get_object_or_404(Movie, id=id)

    has_subscription = False
    if request.user.is_authenticated:
        has_subscription = Subscription.objects.filter(
            user=request.user,
            is_active=True
        ).exists()

    return render(
        request,
        'content/movie_detail.html',
        {
            'movie': movie,
            'has_subscription': has_subscription
        }
    )
