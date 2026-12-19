from django.shortcuts import render, get_object_or_404
from django.db.models import Q
from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import FeedbackForm
from .models import Books
from .forms import SearchForm


def book_list(request):
    books = Books.objects.all()  

    return render(request, 'books/book_list.html', {'books': books})


def book_detail(request, book_id):

    book = get_object_or_404(Books, id=book_id)

    return render(request, 'books/book_detail.html', {'book': book})


def search_books(request):
    query = request.GET.get('q', '') 
    query = query.strip().lower()  

    if query:
        words = query.split() 
        filters = Q() 

        for word in words:
            filters |= Q(title__icontains=word)  

        books = Books.objects.filter(filters)  
    else:
        books = []

    return render(request, 'books/search.html', {'books': books})



def search_books(request):
    if request.method == 'POST':
        form = SearchForm(request.POST)
        if form.is_valid():
            query = form.cleaned_data['q']
            if form.cleaned_data['search_by'] == 'title':
                books = Books.objects.filter(title__icontains=query)
            else:
                books = Books.objects.filter(author__name__icontains=query)
            if form.cleaned_data['has_image']:
                books = books.exclude(img_src='')
            books = books.order_by(form.cleaned_data['sort'])
            return render(request, 'books/search.html', {'books': books})
        
        return render(request, 'books/search.html', {'form': form})
    return render(request, 'books/search.html')



def feedback(request):
    if request.method == "POST":
        form = FeedbackForm(request.POST)
        if form.is_valid():
            name = form.cleaned_data["name"]
            messages.success(request, f"Спасибо, {name}! Сообщение отправлено.")
            return redirect("feedback")
    else:
        form = FeedbackForm()
    return render(request, "books/feedback.html", {"form": form})




from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import FeedbackForm

from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import FeedbackForm

def feedback(request):
    if request.method == 'POST':
        form = FeedbackForm(request.POST)
        if form.is_valid():
            name = form.cleaned_data['name']
            email = form.cleaned_data['email']
            form_message = form.cleaned_data['message']
            
            
            with open('feedback.txt', 'a', encoding='utf-8') as f:
                f.write(f"Имя: {name} | Email: {email} | Сообщение: {form_message}\n")
                
            messages.success(request, f'Спасибо за обратную связь, {name}.')
            return redirect('feedback')
    else:
        form = FeedbackForm()
    return render(request, 'books/feedback.html', {'form': form})
