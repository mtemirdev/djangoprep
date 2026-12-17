from django.shortcuts import render, get_object_or_404
from .models import City


def city_list(request):
    cities = City.objects.all()

    query = request.GET.get("q")
    if query:
        cities = cities.filter(name__icontains=query)

    context = {
        "title": "Города",
        "cities": cities,
        "query": query or "",
    }

    return render(request, "cities/city_list.html", context)


def city_detail(request, city_id):
    city = get_object_or_404(City, id=city_id)

    return render(
        request,
        "cities/city_detail.html",
        {"city": city}
    )