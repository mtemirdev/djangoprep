from django.http import HttpResponse

def home(request):
    return HttpResponse("<h1>Главная страница</h1><p>Добро пожаловать на сайт!</p>")

def about(request):
    return HttpResponse("<h1>О нас</h1><p>Мы студенты курса «Веб-программирование».</p>")

def contacts(request):
    return HttpResponse("<h1>Контакты</h1><p>Email: info@example.com</p>")