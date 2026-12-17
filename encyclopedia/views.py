from django.shortcuts import render, redirect
import markdown2

from . import util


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