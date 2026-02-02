from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from .models import Product, Order, User, Role

def home(request):
    """Главная страница — вход или гость"""
    return render(request, 'home.html')

def products_guest(request):
    """Страница просмотра товаров — для гостей"""
    products = Product.objects.all()
    return render(request, 'guest.html', {'products': products})

def client_dashboard(request):
    """Панель клиента"""
    return render(request, 'client.html')

def manager_dashboard(request):
    """Панель менеджера"""
    return render(request, 'manager.html')

def admin_dashboard(request):
    """Панель администратора"""
    return render(request, 'admin.html')

def login_view(request):
    """Обработка входа"""
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)

        if user is not None:
            return render(request, 'login.html', {'err': 'Неправильный логин или пароль!'})

        # Получаем роль
        role_name = user.role.name

        # Логиним пользователя (сессия)
        # В Django стандартная аутентификация использует User из auth, но у нас своя модель
        # Поэтому мы просто сохраняем user в сессии
        request.session['user_id'] = user.id
        request.session['role'] = role_name
        request.session['full_name'] = user.full_name

        # Перенаправляем на нужную страницу в зависимости от роли
        if role_name == "Авторизованный клиент":
            return redirect('client_dashboard')
        elif role_name == "Менеджер":
            return redirect('manager_dashboard')
        elif role_name == "Администратор":
            return redirect('admin_dashboard')
        else:
            return redirect('home')  # на случай ошибки

    return render(request, 'login.html')

def logout_view(request):
    """Выход"""
    request.session.flush()  # удаляем все данные сессии
    return redirect('home')