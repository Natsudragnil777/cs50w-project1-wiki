from django.shortcuts import render, redirect
import markdown2
from . import util
from .forms import NewPageForm , EditPageForm
import random

def index(request):
    return render(request, "encyclopedia/index.html", {
        
        "entries": util.list_entries()
    })

def entry(request, title):
    content = util.get_entry(title)
    if content is None:
        return render(request, "encyclopedia/error.html", {
            "message": "The requested page was not found."
        }, status=404)
    return render(request, "encyclopedia/entry.html", {
        "title": title,
        "content": markdown2.markdown(content)
    })


def search(request):
    query = request.GET.get("q","").strip()
    entries = util.list_entries()
    
    if not query:
        return redirect("encyclopedia:index")
    
    for name in entries:
        if query.lower() == name.lower():
            return redirect("encyclopedia:entry" , title=name)
        
    results = [name for name in entries if query.lower() in name.lower()]
    return render(request , "encyclopedia/search.html", {
        "query": query ,
        "results" : results
    })



def new(request):
    if request.method == "POST":
        form = NewPageForm(request.POST)
        if form.is_valid():
            title = form.cleaned_data["title"]
            content = form.cleaned_data["content"].replace("\r\n", "\n")
            
            if any(title.lower() == name.lower() for name in util.list_entries()):
                form.add_error("title", "An entry with this title already exists.")
            else:
                util.save_entry(title , content)
                return redirect("encyclopedia:entry" , title=title)
        
        return render(request , "encyclopedia/new.html" , {
            "form" : form
        })
    return render(request , "encyclopedia/new.html" ,{
     "form" : NewPageForm()
    })



def edit(request , title):
    content = util.get_entry(title) 
    if content is None:
        return render(request , "encyclopedia/error.html" ,{
            "message": "The requested page was not found."
        })
    if request.method == "POST":
        form = EditPageForm(request.POST)
        if form.is_valid():
            content = form.cleaned_data["content"]
            util.save_entry(title , content)
            return redirect("encyclopedia:entry" , title=title)
    else:
        form = EditPageForm(initial={"content" : content})
    return render(request, "encyclopedia/edit.html", {
        "title": title,
        "form": form
    })


def random_page(request):
    entries = util.list_entries()
    if entries is None:
        return redirect("encyclopedia:index")
    return redirect("encyclopedia:entry", title= random.choice(entries))

