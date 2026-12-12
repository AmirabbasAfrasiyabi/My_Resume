from django.shortcuts import redirect, render
from .models import AboutContent


def localized_value(item, field, lang):
    return (getattr(item, f"{field}_{lang}", "") if item else ""), lang


def home(request, lang="en", track="software"):
    if lang not in {"en", "fa"}:
        lang = "en"
    if track not in {"software", "mechanical"}:
        track = "software"
    content_items = AboutContent.objects.filter(is_active=True, track=track).order_by("sort_order", "id")
    sections = {}
    for key, _ in AboutContent.SECTION_CHOICES:
        items = list(content_items.filter(section=key))
        first = items[0] if items else None
        title, _ = localized_value(first, "section_title", lang)
        entries = []
        for item in items:
            heading, _ = localized_value(item, "heading", lang)
            organization, _ = localized_value(item, "organization", lang)
            period, _ = localized_value(item, "period", lang)
            body, _ = localized_value(item, "body", lang)
            if heading or organization or period or body:
                entries.append({"heading": heading, "organization": organization, "period": period, "body": body})
        sections[key] = {
            "title": title or ("In progress." if lang == "en" else "در دست اجراست."),
            "title_lang": lang,
            "entries": entries,
        }
    return render(request, "resume/index.html", {"lang": lang, "track": track, "sections": sections})

def legacy_resume(request, lang="en", track="software"):
    if lang == "fa":
        destination = "resume-fa-mechanical" if track == "mechanical" else "resume-fa-software"
    else:
        destination = "resume-en-mechanical" if track == "mechanical" else "resume-en-software"
    return redirect(destination, permanent=True)
