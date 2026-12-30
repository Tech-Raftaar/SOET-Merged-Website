# Deploying SOET Website on PythonAnywhere

This project is pre-configured for **PythonAnywhere** with SQLite (`db.sqlite3`), `whitenoise` for static files, and a `media/` folder for admin-uploaded images & PDFs.

## 1. Upload Code & Create Virtual Environment
In a **PythonAnywhere Bash console**:
```bash
cd ~
# Clone or upload your project to ~/website-final
cd ~/website-final
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## 2. Prepare Database & Static Files
```bash
python manage.py migrate
python manage.py seed_initial_data
python manage.py createsuperuser
python manage.py collectstatic --noinput
```

## 3. Configure Web App in PythonAnywhere
1. Go to the **Web** tab → **Add a new web app** → **Manual configuration** → choose your Python version.
2. Set **Virtualenv** path to:
   `/home/<your-username>/website-final/.venv`
3. Open the **WSGI configuration file** and replace its contents with:
   ```python
   import os
   import sys

   path = '/home/<your-username>/website-final'
   if path not in sys.path:
       sys.path.insert(0, path)

   os.environ['DJANGO_SETTINGS_MODULE'] = 'config.settings'
   os.environ['DJANGO_DEBUG'] = 'False'
   os.environ['DJANGO_ALLOWED_HOSTS'] = '<your-username>.pythonanywhere.com'
   os.environ['DJANGO_SECRET_KEY'] = 'replace-with-a-strong-random-secret-key'

   from django.core.wsgi import get_wsgi_application
   application = get_wsgi_application()
   ```
4. Under **Static files** in the **Web** tab, add two mappings:
   - URL: `/static/` → Directory: `/home/<your-username>/website-final/staticfiles`
   - URL: `/media/` → Directory: `/home/<your-username>/website-final/media`
5. Click **Reload `<your-username>.pythonanywhere.com`**.

## 4. Using the Admin Panel
Visit `https://<your-username>.pythonanywhere.com/admin/` to:
- Upload the **Sanskaram University** and **Tech Raftaar** logos under **Site Settings & Logos**.
- Edit faculty profiles, upload syllabus/PYQ PDFs, post notices, and add event photos.
