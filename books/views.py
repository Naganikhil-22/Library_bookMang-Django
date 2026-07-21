from django.shortcuts import render,redirect
from .models import Book
from .forms import BookForm

def home(request):

    if request.method=="POST":

        form=BookForm(request.POST)

        if form.is_valid():

            form.save()

            return redirect("/")

    else:

        form=BookForm()

    books=Book.objects.all()

    return render(request,"index.html",{

        "form":form,

        "books":books

    })


def delete_book(request,id):

    book=Book.objects.get(id=id)

    book.delete()

    return redirect("/")