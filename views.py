from django.shortcuts import render, get_object_or_404, redirect
from kitob.models import BookModel,AuthorModel,CategoryModel
from kitob.forms import AuthorModelForm, BookModelForm, CategoryModelForm


def home_view(request):
    category_id = request.GET.get('category')  # URL'dan category ID sini oladi
    categories = CategoryModel.objects.all()

    if category_id:
        # Agar kategoriya tanlangan bo'lsa, filtrlaymiz
        books = BookModel.objects.filter(category_id=category_id)
    else:
        # Hech narsa tanlanmasa, hamma kitoblar chiqadi
        books = BookModel.objects.all()

    context = {
        'books': books,
        'categories': categories,
        'selected_cat': category_id  # Qaysi kategoriya faolligini tekshirish uchun
    }
    return render(request, 'index.html', context)


def detail_view(request, pk):
    book = BookModel.objects.get(pk=pk)

    context = {
        'book': book
    }

    return render(request, 'book.html', context)


def author_create_view(request):
    form = AuthorModelForm(request.POST)

    if form.is_valid():
        form.save()

        return redirect('books:home')

    else:
        form = AuthorModelForm()

    context = {
        'form': form
    }

    return render(request, 'author-create.html', context)





def book_update_view(request, pk):
    book = get_object_or_404(BookModel, pk=pk)
    authors = AuthorModel.objects.all()
    categories = CategoryModel.objects.all()

    if request.method == 'POST':
        form = BookModelForm(request.POST, request.FILES, instance=book)

        if form.is_valid():
            form.save()
            return redirect('books:home')
    else:
        form = BookModelForm(instance=book)

    context = {
        'book': book,
        'form': form,
        'authors': authors,
        'categories': categories
    }

    return render(request, 'book-update.html', context)

def book_create_view(request):
    if request.method == 'POST':
        form = BookModelForm(request.POST, request.FILES)

        if form.is_valid():
            form.save()
            return redirect('books:home')

    else:
        form = BookModelForm()


    authors = AuthorModel.objects.all()
    categories = CategoryModel.objects.all()

    context = {
        'form': form,
        'authors': authors,
        'categories': categories
    }

    return render(request, 'book-create.html', context)

def book_delete_view(request, pk):
    book = get_object_or_404(BookModel, pk=pk)
    if request.method == 'POST':
        book.delete()
        return redirect('books:home')

    return render(request, 'delete-book.html', {'book': book})


def author_update_view(request, pk):
    author = get_object_or_404(AuthorModel, pk=pk)

    if request.method == 'POST':
        form = AuthorModelForm(request.POST, instance=author)
        if form.is_valid():
            form.save()
            return redirect('books:home')
    else:
        # Agar POST bo'lmasa (sahifa shunchaki ochilsa)
        form = AuthorModelForm(instance=author)

    # DIQQAT: Bu qismlar if/else dan tashqarida, eng chetda bo'lsin!
    context = {
        'form': form
    }

    return render(request, 'author-update.html', context)



def category_update_view(request, pk):
    category = get_object_or_404(CategoryModel, pk=pk)

    if request.method == 'POST':
        # Bu yerda ham Form deb yozilishi kerak
        form = CategoryModelForm(request.POST, instance=category)
        if form.is_valid():
            form.save()
            return redirect('books:home')
    else:
        form = CategoryModelForm(instance=category)

    context = {
        'form': form
    }
    return render(request, 'category-update.html', context)


def author_delete_view(request, pk):
    author = get_object_or_404(AuthorModel, pk=pk)
    if request.method == 'POST':
        author.delete()
        return redirect('books:home')  # http://localhost:8000/

    return render(request, template_name='author-delete.html', context={'author': author})


def category_delete_view(request, pk):
    category = get_object_or_404(CategoryModel, pk=pk)

    if request.method == 'POST':
        category.delete()
        return redirect('books:home')

    return render(request, 'category-delete.html', {'category': category})


def category_create_view(request):
    form = CategoryModelForm(request.POST)

    if form.is_valid():
        form.save()

        return redirect('books:home')

    else:
        form = CategoryModelForm()

    context = {
        'form': form
    }

    return render(request, 'category-create.html',context)