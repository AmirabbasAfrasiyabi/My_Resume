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

## Edit the About section in Django Admin

Run database migrations and create your own admin account:

```powershell
py manage.py migrate
py manage.py createsuperuser
py manage.py runserver
```

Open `http://127.0.0.1:8000/admin/`, sign in, and choose **About section items**. Each item belongs to either **Software Engineering** or **Mechanical Engineering** and appears in that card. Add one item per paragraph or content block, enter its English and Persian heading/body, set its order, and leave **Active** enabled. The site displays the matching language and falls back to the other language when one translation is left blank. Each card has its own localized “In progress” message until it has active content.
