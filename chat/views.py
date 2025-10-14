from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q
from .models import ChatMessage
from .forms import MessageForm
from django.shortcuts import get_object_or_404
from django.contrib.auth import get_user_model

User = get_user_model()
@login_required
def start_chat(request, user_id):
    """Начать чат с пользователем"""
    receiver = get_object_or_404(User, id=user_id)


    # Проверяем, не пытается ли пользователь начать чат с самим собой
    if receiver == request.user:
        return redirect('chat_list')

    # Перенаправляем в существующий чат или создаем новый
    return redirect('chat_with_user', user_id=user_id)


@login_required
def chat_list_user(request):
    """Список чатов с пользователями"""
    # Получаем уникальных пользователей, с которыми есть переписка
    user_chats = ChatMessage.objects.filter(
        Q(sender=request.user) | Q(receiver=request.user)
    ).values('sender', 'receiver').distinct()

    chat_partners = []
    for chat in user_chats:
        if chat['sender'] != request.user.id:
            partner_id = chat['sender']
        else:
            partner_id = chat['receiver']

        # Добавляем только уникальных партнеров
        if partner_id not in [p.id for p in chat_partners]:
            partner = User.objects.get(id=partner_id)
            chat_partners.append(partner)

    return render(request, 'chat/chat_list.html', {
        'chat_partners': chat_partners
    })


@login_required
def chat_with_user(request, user_id):
    """Чат с конкретным пользователем"""

    partner = get_object_or_404(User, id=user_id)
    print(f"🔍 DEBUG: Начало функции. User: {request.user}, Partner: {partner}")



    # Получаем историю сообщений
    chat_messages = ChatMessage.objects.filter(
        Q(sender=request.user, receiver=partner) |
        Q(sender=partner, receiver=request.user)
    ).order_by('timestamp')
    print(f"🔍 DEBUG: Найдено сообщений в истории: {chat_messages.count()}")

    # Помечаем сообщения как прочитанные
    ChatMessage.objects.filter(
        sender=partner,
        receiver=request.user,
        is_read=False
    ).update(is_read=True)

    if request.method == 'POST':
        print("🔍 DEBUG: Получен POST запрос")
        print(f"🔍 DEBUG: POST данные: {request.POST}")
        form = MessageForm(request.POST)
        print(f"🔍 DEBUG: Форма валидна: {form.is_valid()}")
        if form.is_valid():
            print("🔍 DEBUG: Форма валидна - сохраняем сообщение")
            message = form.save(commit=False)
            message.sender = request.user
            message.receiver = partner
            message.save()
            print(f"✅ DEBUG: Сообщение сохранено! ID: {message.id}")
            return redirect('chat_with_user', user_id=user_id)
    else:
        print("🔍 DEBUG: GET запрос - создаем пустую форму")
        form = MessageForm()

    return render(request, 'chat/chat.html', {
        'partner': partner,
        'chat_messages': chat_messages,
        'form': form
    })


@login_required
def user_list(request):
    """Список всех пользователей для начала чата"""
    users = User.objects.exclude(id=request.user.id)  # Исключаем текущего пользователя

    return render(request, 'chat/user_list.html', {
        'users': users
    })
