from django.shortcuts import render, redirect

def home(request):
    lang = request.GET.get("lang", "en")
    if lang not in {"en", "fa"}: lang = "en"
    return render(request, "resume/index.html", {"lang": lang})

def legacy_resume(request, lang="en"):
    return redirect("/?lang=fa" if lang == "fa" else "/", permanent=True)
