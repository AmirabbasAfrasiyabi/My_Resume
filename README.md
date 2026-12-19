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


