from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.contrib.messages.views import SuccessMessageMixin
from django.shortcuts import render, redirect
from django.template.defaulttags import comment
from django.utils import timezone
from django.views.generic import ListView
from django.views.generic import UpdateView, DeleteView, CreateView, DetailView
from django.urls import reverse_lazy
from .models import Post
from .forms import PostForm, CommentForm


class PostCreateView(LoginRequiredMixin, SuccessMessageMixin, CreateView):
    model = Post
    form_class = PostForm
    template_name = 'blog/create_post.html'
    success_message = ("Пост создан")
    success_url = reverse_lazy('post_list')

    def form_valid(self, form):
        form.instance.author = self.request.user  # Присваиваем текущего пользователя как автора
        return super().form_valid(form)


class PostUpdateView(LoginRequiredMixin, UserPassesTestMixin, SuccessMessageMixin, UpdateView):
    model = Post
    form_class = PostForm
    template_name = 'blog/update_post.html'
    success_message = ("Пост успешно обновлен!")
    success_url = reverse_lazy('post_list')

    def test_func(self):
        """
        Проверяем, что пользователь является автором поста
        или имеет права staff/superuser
        """
        post = self.get_object()
        return (self.request.user == post.author or
                self.request.user.is_staff or
                self.request.user.is_superuser)

    def handle_no_permission(self):
        """Обработка случая, когда пользователь не имеет прав"""
        from django.contrib import messages
        from django.shortcuts import redirect

        messages.error(self.request, "У вас нет прав для редактирования этого поста.")
        return redirect('post_list')

    def form_valid(self, form):
        form.instance.сreated_date = timezone.now()
        form.save()
        return super().form_valid(form)


def index(request):
    return render(request, 'index.html')


class PostEditView(LoginRequiredMixin, DetailView):
    model = Post
    template_name = 'blog/post.html'
    form_class = CommentForm
    context_object_name = 'post'

    def get_context_data(self, **kwargs):
        """Добавляем комментарии и форму в контекст"""
        context = super().get_context_data(**kwargs)
        post = self.get_object()

        # Добавляем комментарии
        context['comments'] = post.comments.filter(active=False)
        # Добавляем форму комментария
        context['comment_form'] = CommentForm()

        return context

    def post(self, request, *args, **kwargs):
        """Обрабатываем POST-запрос для добавления комментария"""
        self.object = self.get_object()
        form = CommentForm(request.POST)

        if form.is_valid():
            return self.form_valid(form)
        else:
            return self.form_invalid(form)

    def form_valid(self, form):
        """Действия при валидной форме"""
        if not self.request.user.is_authenticated:
            messages.error(self.request, 'Для добавления комментария необходимо войти в систему.')
            return redirect('login')

        comment = form.save(commit=False)
        comment.post = self.object
        comment.author = self.request.user
        comment.save()

        messages.success(self.request, 'Комментарий успешно добавлен!')
        return redirect('post', pk=self.object.pk)

    def form_invalid(self, form):
        """Действия при невалидной форме"""
        context = self.get_context_data(comment_form=form)
        messages.error(self.request, 'Пожалуйста, исправьте ошибки в форме.')
        return self.render_to_response(context)


def post_list(request):
    posts = Post.objects.all()
    return render(request, 'blog/post_list.html', {'posts': posts})


@login_required
def post_list_user(request):
    posts = Post.objects.filter(author=request.user)
    return render(request, 'blog/post_list_user.html', {'posts': posts})


class PostDeleteView(LoginRequiredMixin, UserPassesTestMixin, SuccessMessageMixin, DeleteView):
    model = Post
    template_name = 'blog/delete.html'
    success_message = ("Пост удален")
    success_url = reverse_lazy('post_list')

    def test_func(self):
        """
        Проверяем, что пользователь является автором поста
        или имеет права staff/superuser
        """
        post = self.get_object()
        return (self.request.user == post.author or
                self.request.user.is_staff or
                self.request.user.is_superuser)

    def handle_no_permission(self):
        """Обработка случая, когда пользователь не имеет прав"""
        from django.contrib import messages
        from django.shortcuts import redirect

        messages.error(self.request, "У вас нет прав для удаления этого поста.")
        return redirect('post_list')
