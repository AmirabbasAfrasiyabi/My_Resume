from django.shortcuts import redirect, render
from django.utils.html import strip_tags
import jdatetime
from .models import (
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
    about = AboutProfile.objects.filter(
        is_active=True, resume_type_id=track
    ).first()
    hero_row = HeroProfile.objects.filter(
        is_active=True, resume_type_id=track
    ).first()
    track_profile = ResumeTrackProfile.objects.filter(
        slug=track
    ).first()
    section_titles = SectionTitles.objects.filter(
        resume_type_id=track
    ).first()
    contacts = ContactProfile.objects.filter(
        is_active=True, resume_type_id=track
    ).first()
    labels = {}
    for key in ("about", "experiences", "education", "skills", "contact"):
        value = localized_value(section_titles, key, lang)
        labels[key] = value or ("In progress." if lang == "en" else "در دست اجراست.")
    current_work = "Currently Working Here" if lang == "en" else "همچنان مشغول فعالیت در این شرکت هستم"
    current_study = "Currently Studying" if lang == "en" else "همچنان مشغول تحصیل هستم"
    experiences = [
        {"item": item, "title": localized_value(item, "title", lang), "company": localized_value(item, "company_name", lang), "description": localized_value(item, "description", lang), "period": date_range(item, lang, current_work)}
        for item in WorkExperience.objects.filter(is_active=True, resume_type_id=track)
    ]
    education = [
        {"item": item, "title": localized_value(item, "title", lang), "institution": localized_value(item, "institution", lang), "description": localized_value(item, "description", lang), "period": date_range(item, lang, current_study)}
        for item in EducationRecord.objects.filter(is_active=True, resume_type_id=track)
    ]
    categories = SkillCategory.objects.filter(is_active=True, resume_type_id=track).prefetch_related("skills")
    skill_groups = []
    for category in categories:
        skill_groups.append({"name": localized_value(category, "name", lang), "icon": category.icon, "skills": [{"name": localized_value(skill, "name", lang), "icon": skill.icon} for skill in category.skills.filter(is_active=True)]})
    contact_cards = []
    candidates = [
        ("github", "GitHub", contacts.github_url if contacts else "", contacts.github_url if contacts else ""),
        ("linkedin", "LinkedIn", contacts.linkedin_url if contacts else "", contacts.linkedin_url if contacts else ""),
        ("email", "Email", about.email if about else "", f"mailto:{about.email}" if about and about.email else ""),
        ("phone", "Phone", about.phone_number if about else "", f"tel:{about.phone_number}" if about and about.phone_number else ""),
    ]
    contact_cards = [
        {
            "kind": kind,
            "label": (
                label
                if lang == "en"
                else {
                    "github": "گیت‌هاب",
                    "linkedin": "لینکدین",
                    "email": "ایمیل",
                    "phone": "تلفن",
                }[kind]
            ),
            "value": value,
            "href": href,
        }
        for kind, label, value, href in candidates
        if value
    ]

    # Hero (top of page) — HeroProfile only
    # Job title = selected track name (2 careers)
    job_title = ""
    if track_profile:
        job_title = localized_value(
            track_profile, "name", lang
        )
    hero = {
        "first_name": localized_value(
            hero_row, "first_name", lang
        ),
        "last_name": localized_value(
            hero_row, "last_name", lang
        ),
        "job_title": job_title,
        # Plain text only — strip HTML from editor
        "description": strip_tags(
            localized_value(
                hero_row, "tagline", lang
            )
            or ""
        ).strip(),
        "full_name": "",
    }
    if hero["first_name"] or hero["last_name"]:
        hero["full_name"] = (
            f"{hero['first_name']} {hero['last_name']}"
        ).strip()

    # About section (below switcher) — AboutProfile
    about_text = (
        localized_value(about, "intro", lang)
        or localized_value(about, "description", lang)
    )

    context = {
        "lang": lang,
        "track": track,
        "labels": labels,
        "about": about,
        "hero": hero,
        "about_text": about_text,
        "contacts": contacts,
        "experiences": experiences,
        "education": education,
        "skill_groups": skill_groups,
        "contact_cards": contact_cards,
    }
    return render(
        request, "resume/index.html", context
    )


def legacy_resume(request, lang="en", track="software"):
    if lang == "fa":
        destination = "resume-fa-mechanical" if track == "mechanical" else "resume-fa-software"
    else:
        destination = "resume-en-mechanical" if track == "mechanical" else "resume-en-software"
    return redirect(destination, permanent=True)

