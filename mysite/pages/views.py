from django.http import HttpResponse
from django.http import HttpResponse, Http404
from django.shortcuts import render, redirect
from django.http import JsonResponse
from django.http import HttpResponseNotAllowed
from django.views.decorators.http import require_POST
from django.http import HttpResponse, Http404
from django.shortcuts import render

MESSAGES = []   # временное хранилище, пока нет базы данных
 
PRODUCTS = [
    {"id": 1, "name": "Ноутбук", "price": 450000},
    {"id": 2, "name": "Смартфон", "price": 220000},
    {"id": 3, "name": "Наушники", "price": 35000},
    {"id": 4, "name": "Клавиатура", "price": 18000},
    {"id": 5, "name": "Монитор", "price": 120000},
]

# Задание А
def calculate_square(request, n):
    square = n ** 2
    return HttpResponse(f"Квадрат числа {n} равен {square}")

# Задание Б
# Список городов в виде словарей
cities = [
    {"id": 1, "name": "Бишкек", "population": 1200000},
    {"id": 2, "name": "Ош", "population": 320000},
    {"id": 3, "name": "Каракол", "population": 85000},
    {"id": 4, "name": "Токмок", "population": 75000},
]


# 1. Список городов и поиск
def city_list(request):
    q = request.GET.get("q", "").strip().lower()

    filtered_cities = [
        city for city in cities
        if q in city["name"].lower()
    ]

    result = "<h1>Список городов</h1>"
    result += """
        <form method="get">
            <input type="text" name="q" placeholder="Поиск города">
            <button type="submit">Найти</button>
        </form>
    """

    for city in filtered_cities:
        result += (
            f'<p><a href="/cities/{city["id"]}/">'
            f'{city["name"]}</a> — '
            f'население: {city["population"]:,}</p>'
        )

    if not filtered_cities:
        result += "<p>Города не найдены.</p>"

    return HttpResponse(result)


# 2. Страница отдельного города
def city_detail(request, city_id):
    for city in cities:
        if city["id"] == city_id:
            return HttpResponse(
                f"<h1>{city['name']}</h1>"
                f"<p>Население: {city['population']:,}</p>"
            )

    raise Http404("Город не найден")


# 3. Количество городов
def city_count(request):
    return HttpResponse(
        f"Количество городов в списке: {len(cities)}"
    )

def request_info(request):
    html = (
        f"<p>Метод: {request.method}</p>"
        f"<p>Путь: {request.path}</p>"
        f"<p>Параметры GET: {dict(request.GET)}</p>"
        f"<p>Браузер: {request.META.get('HTTP_USER_AGENT', '-')}</p>"
    )
    return HttpResponse(html)

@require_POST
def subscribe(request):
    if request.method != "POST":
        return HttpResponseNotAllowed(["POST"])
    email = request.POST.get("email", "")
    return HttpResponse(f"Подписка оформлена: {email}")

def api_products(request):
    return JsonResponse({"count": len(PRODUCTS), "items": PRODUCTS})
 
def api_product(request, product_id):
    for item in PRODUCTS:
        if item["id"] == product_id:
            return JsonResponse(item)
    return JsonResponse({"error": "not found"}, status=404) 

def feedback(request):
    if request.method == "POST":
        name = request.POST.get("name", "").strip()
        message = request.POST.get("message", "").strip()
        if name and message:
            MESSAGES.append({"name": name, "message": message})
            return redirect("pages:feedback_done")
    return render(request, "pages/feedback.html")
 
def feedback_done(request):
    return HttpResponse(
        f"<h1>Спасибо!</h1><p>Получено сообщений: {len(MESSAGES)}</p>"
        '<a href="/feedback/">Отправить ещё</a>'
    )

def product_list(request):
    lines = ["<h1>Каталог</h1>", "<ul>"]
    for item in PRODUCTS:
        lines.append(
            f'<li><a href="/products/{item["id"]}/">{item["name"]}</a></li>'
        )
    lines.append("</ul>")
    return HttpResponse("".join(lines))

def product_detail(request, product_id):
    for item in PRODUCTS:
        if item["id"] == product_id:
            return HttpResponse(
                f"<h1>{item['name']}</h1>"
                f"<p>Цена: {item['price']} сом</p>"
                '<a href="/products/">Назад к каталогу</a>'
            )
    raise Http404("Товар не найден")

def search(request):
    q = request.GET.get("q", "").strip().lower()
    found = [i for i in PRODUCTS if q in i["name"].lower()]
    if not q:
        return HttpResponse("Введите запрос: /search/?q=ноут")
    if not found:
        return HttpResponse(f"По запросу «{q}» ничего не найдено")
    names = ", ".join(i["name"] for i in found)
    return HttpResponse(f"Найдено: {names}")

def greet(request):
    name = request.GET.get("name", "Гость")
    return HttpResponse(f"<h1>Привет, {name}!</h1>")

def home(request):
    return HttpResponse("<h1>Главная страница</h1><p>Добро пожаловать на сайт!</p>")

def about(request):
    return HttpResponse("<h1>О нас</h1><p>Мы студенты курса «Веб-программирование».</p>")

def contacts(request):
    return HttpResponse("<h1>Контакты</h1><p>Email: info@example.com</p>")