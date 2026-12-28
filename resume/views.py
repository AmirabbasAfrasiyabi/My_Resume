import re
from html import unescape

import jdatetime
from django.shortcuts import redirect, render
from django.utils.html import strip_tags

from .models import (
    AboutFact,
    AboutProfile,
    ContactProfile,
    EducationRecord,
    HeroProfile,
    ResumeTrack,
    ResumeTrackProfile,
    SectionTitles,
    SkillCategory,
    WorkExperience,
)


def localized_value(item, field, lang):
    if item is None:
        return ""
    localize = getattr(item, "localized", None)
    return localize(field, lang) if localize else getattr(item, f"{field}_{lang}", "")


def plain_text(value):
    spaced = re.sub(r"(</p>|<br\s*/?>|</li>)", r"\1 ", value or "")
    return re.sub(r"[ \t\r\n]+", " ", unescape(strip_tags(spaced))).strip()


def localize_digits(value, lang):
    if lang != "fa":
        return value
    return value.translate(str.maketrans("0123456789", "۰۱۲۳۴۵۶۷۸۹"))


def display_date(value, lang):
    if not value:
        return ""
    if lang == "fa":
        return localize_digits(jdatetime.date.fromgregorian(date=value).strftime("%Y/%m"), lang)
    return value.strftime("%b %Y")


def date_range(item, lang, current_label):
    start = display_date(item.start_date, lang)
    end = display_date(item.end_date, lang)
    if item.is_current:
        end = current_label
    elif not end:
        legacy_period = localized_value(item, "period_label", lang)
        if legacy_period:
            return legacy_period
    if start and end:
        return f"{start} — {end}"
    return start or end or localized_value(item, "period_label", lang)


def home(request, lang="en", track="software"):
    if lang not in {"en", "fa"}:
        lang = "en"
    if track not in {choice.value for choice in ResumeTrack}:
        track = ResumeTrack.SOFTWARE
    about = AboutProfile.objects.filter(is_active=True, resume_type_id=track).first()
    hero_row = HeroProfile.objects.filter(is_active=True, resume_type_id=track).first()
    track_profile = ResumeTrackProfile.objects.filter(slug=track).first()
    section_titles = SectionTitles.objects.filter(resume_type_id=track).first()
    contacts = ContactProfile.objects.filter(is_active=True, resume_type_id=track).first()
    labels = {}
    for key in ("about", "experiences", "education", "skills", "contact"):
        value = localized_value(section_titles, key, lang)
        labels[key] = value or ("In progress." if lang == "en" else "در دست اجراست.")
    ui = {
        name: localized_value(section_titles, name, lang)
        for name in ("contact_button", "back_to_top", "current_work", "current_study", "github_label", "linkedin_label", "email_label", "phone_label")
    }
    experiences = [
        {"item": item, "title": localized_value(item, "title", lang), "company": localized_value(item, "company_name", lang), "description": localized_value(item, "description", lang), "period": date_range(item, lang, ui["current_work"])}
        for item in WorkExperience.objects.filter(is_active=True, resume_type_id=track)
    ]
    education = [
        {"item": item, "title": localized_value(item, "title", lang), "institution": localized_value(item, "institution", lang), "description": localized_value(item, "description", lang), "period": date_range(item, lang, ui["current_study"])}
        for item in EducationRecord.objects.filter(is_active=True, resume_type_id=track)
    ]
    categories = SkillCategory.objects.filter(is_active=True, resume_type_id=track).prefetch_related("skills")
    skill_groups = [
        {
            "name": localized_value(category, "name", lang),
            "icon": category.icon,
            "skills": [{"name": localized_value(skill, "name", lang), "icon": skill.icon} for skill in category.skills.filter(is_active=True)],
        }
        for category in categories
    ]
    candidates = [
        ("github", contacts.github_url if contacts else "", contacts.github_url if contacts else ""),
        ("linkedin", contacts.linkedin_url if contacts else "", contacts.linkedin_url if contacts else ""),
        ("email", about.email if about else "", f"mailto:{about.email}" if about and about.email else ""),
        ("phone", about.phone_number if about else "", f"tel:{about.phone_number}" if about and about.phone_number else ""),
    ]
    contact_cards = [
        {"kind": kind, "label": ui[f"{kind}_label"], "value": value, "href": href}
        for kind, value, href in candidates
        if value
    ]
    job_title = localized_value(track_profile, "name", lang)
    hero = {
        "first_name": localized_value(hero_row, "first_name", lang),
        "last_name": localized_value(hero_row, "last_name", lang),
        "job_title": job_title,
        "description": strip_tags(localized_value(hero_row, "tagline", lang) or "").strip(),
        "full_name": "",
    }
    if hero["first_name"] or hero["last_name"]:
        hero["full_name"] = f"{hero['first_name']} {hero['last_name']}".strip()
    titles = {}
    for key in ("about", "experiences", "education", "skills", "contact"):
        head, _, tail = plain_text(localized_value(section_titles, key, lang)).rpartition(" ")
        titles[key] = {"key": key, "head": head, "tail": tail}
    intro = plain_text(localized_value(about, "intro", lang))
    description = plain_text(localized_value(about, "description", lang))
    heading = plain_text(localized_value(section_titles, "about", lang))
    if not heading and description:
        heading = intro
    about_text = description or (intro if intro != heading else "")
    about_lead = intro if intro.casefold() != heading.casefold() and intro != about_text else ""
    head, _, tail = heading.rpartition(" ")
    titles["about"] = {"key": "about", "head": head, "tail": tail}
    about_title = localized_value(section_titles, "about", lang) or (
        "درباره ما" if lang == "fa" else "About Us"
    )
    facts = [
        {"icon": fact.icon, "label": localized_value(fact, "label", lang), "value": localized_value(fact, "value", lang)}
        for fact in AboutFact.objects.filter(is_active=True, resume_type_id=track)
    ]
    context = {
        "facts": facts,
        "about_lead": about_lead,
        "titles": titles,
        "ui": ui,
        "lang": lang,
        "track": track,
        "labels": labels,
        "about": about,
        "hero": hero,
        "about_text": about_text,
        "about_title": about_title,
        "about_keywords": localized_value(about, "highlights", lang),
        "contacts": contacts,
        "experiences": experiences,
        "education": education,
        "skill_groups": skill_groups,
        "contact_cards": contact_cards,
    }
    return render(request, "resume/index.html", context)


def legacy_resume(request, lang="en", track="software"):
    if lang == "fa":
        destination = "resume-fa-mechanical" if track == "mechanical" else "resume-fa-software"
    else:
        destination = "resume-en-mechanical" if track == "mechanical" else "resume-en-software"
    return redirect(destination, permanent=True)
