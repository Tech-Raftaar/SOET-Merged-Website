# SOET Merged Website — Corrected Frontend Integration

## Source split
- **Frontend/design:** copied from `main.zip` / `NEW_WEBSITE` — intro video, intro screen, landing hero, original header/navigation, layout sections, CSS, animations, responsive behavior, footer and scroll interactions.
- **Backend/data:** retained from `YUG-soet-main` — Django apps, models, admin, database, faculty records, events, notices, academic documents, committees, media and routes.

## Run locally (Windows)
1. Extract this ZIP.
2. Open the extracted project folder in VS Code.
3. Open Terminal in VS Code.
4. Run `py -m venv venv`
5. Run `venv\Scripts\activate`
6. Run `pip install -r requirements.txt`
7. Run `py manage.py migrate`
8. Run `py manage.py runserver`
9. Open `http://127.0.0.1:8000/`

## Admin
Open `http://127.0.0.1:8000/admin/`. Existing Django admin registration and source database are retained. Use your own authorized admin credentials.

## Important
- The homepage intro uses the supplied `BEEST.mp4` file from the Main website.
- Faculty, events, notices, academic data and highlights are rendered from UGS80 Django models where available.
- Configure production `SECRET_KEY`, `DEBUG`, `ALLOWED_HOSTS`, database and media/static hosting before deployment. Never commit production credentials.
- A ZIP integrity check and Django template/static syntax checks were performed; a full browser/database deployment test may require installing dependencies and configuring the local environment.


## Latest homepage and faculty refinement
- Homepage scrolling stays on the same homepage; the navigation items scroll smoothly to sections instead of routing away.
- The Home and Contact navigation items also target homepage sections when already on the homepage.
- The faculty area now uses the original UGS80 faculty directory design: dean leadership panel, three-column faculty cards, photo front, flip-to-contact back, email and LinkedIn fields, and full directory link.
- Faculty records are loaded from active UGS80 `FacultyMember` records; dean is shown separately and excluded from the faculty card grid.


## Final requested refinement
- Faculty section uses the original UGS80 `templates/people/directory.html` card layout and flip interaction, including the separate Dean panel, photo/name/designation card front, and email/LinkedIn contact card back.
- Main website visual design remains for the rest of the homepage.
- Homepage is a standard vertical page flow (not a horizontal slider and not scroll-snap). Scrolling does not auto-navigate to another page. Clicking a navigation anchor smoothly scrolls to the chosen section.

## Team & Contributors

**Backend**
* Gaurav Yadav (`https://github.com/gy443811`)
* [Teammate Name] (`[teammate-Github profilr]`
