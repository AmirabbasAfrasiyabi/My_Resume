# Amirabbas Afrasiabi — bilingual portfolio

A bilingual, single-page portfolio built with Django. The navigation menu selects one of four directly addressable resume views:

- `/` — English Software Engineer resume
- `/mechanical/` — English Mechanical Engineer resume
- `/fa/` — Persian Software Engineer resume
- `/fa/mechanical/` — Persian Mechanical Engineer resume

The language control keeps the selected resume track. The logo wordmark remains English in both languages.

## Resume content

The page contains the Hero, About, Experiences, Courses, Education, Skills, and Contact sections. The old `/resume` entry redirects to the English Software Engineer resume.

## Run locally

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
py manage.py runserver
```

Open `http://127.0.0.1:8000/` for English Software Engineer or `http://127.0.0.1:8000/fa/` for Persian Software Engineer.

## Edit resume sections in Django Admin

Run migrations and create an admin account:

```powershell
py manage.py migrate
py manage.py createsuperuser
py manage.py runserver
```

Open `http://127.0.0.1:8000/admin/` and select **Resume section content**. Add one row for each section label (About, Experiences, Education, Skills, and Contact) and each resume track (Software Engineering and Mechanical Engineering). Set the section title in English and Persian, then fill the Heading and body in both languages. The public page selects the matching track and language. A section without body text displays its localized “In progress” message. Hero text and the top navigation are not managed here.


## Data model and extension points

Resume content lives in Django models and is edited in the admin. The page uses a small set of normalized, related tables instead of repeating resume data in templates:

```mermaid
erDiagram
    ResumeTrackProfile ||--o{ AboutProfile : has
    ResumeTrackProfile ||--o{ SectionTitles : labels
    ResumeTrackProfile ||--o{ WorkExperience : includes
    ResumeTrackProfile ||--o{ EducationRecord : includes
    ResumeTrackProfile ||--o{ SkillCategory : groups
    ResumeTrackProfile ||--o| ContactProfile : links
    SkillCategory ||--o{ Skill : contains
    BilingualResumeEntry <|-- WorkExperience : shared_fields
    BilingualResumeEntry <|-- EducationRecord : shared_fields
```

`ResumeTrackProfile` stores the track key and its English and Persian names. All track-specific records point to it through a foreign key. Skills belong to a category, and categories belong to a track. `BilingualResumeEntry` is an abstract model: it provides translated titles and descriptions, dates, ordering, and active state to work and education records without creating a separate database table. Their specific fields (company or institution) stay on their concrete models.

To extend a resume, add or update records in `/admin/`. For a new track, create a `ResumeTrackProfile`, then add its localized section labels and content records. For a new dated section, inherit `BilingualResumeEntry`, add only fields specific to that record, create a migration, and add its query and rendering to the view/template. Keep translated values as paired `_en` and `_fa` fields; use the shared `localized()` method for entries.

Static assets are grouped under `resume/static/resume/`: `css/`, `js/`, `images/`, `fonts/`, and `licenses/`.

See [resume/DATA_MODEL.md](resume/DATA_MODEL.md) for the model relationships and extension steps.
