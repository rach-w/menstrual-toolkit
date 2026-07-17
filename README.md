# The Menstrual Toolkit

A full-stack Django web app supporting menstrual equity advocacy: a searchable
directory of support organizations and a state-by-state tracker for
period-related legislation.

## Features

- **Resource directory** — organizations searchable by state, city, or zip code
  (`blog/views.py::search_feature`, multi-field `Q` lookups).
- **Legislation tracker** — one page per state showing bill status, sponsors,
  and links to official trackers, driven by a single dynamic route
  (`/<state>`) rather than one hardcoded path per state.
- **Interactive advocacy map** — clickable US map (via
  [ClickableMapMaker](https://github.com/switchingbits/clickable-map-maker))
  linking each state to its legislation page.
- **Community submissions** — a form that lets visitors submit an organization
  not yet in the directory; submissions are saved as drafts pending review.

## Stack

Django 4.2, SQLite, Bootstrap 5.

## Running locally

```bash
python -m venv .venv
.venv/Scripts/activate   # or `source .venv/bin/activate` on macOS/Linux
pip install "Django==4.2.2"
python manage.py migrate
python manage.py runserver
```

Then visit `http://127.0.0.1:8000/`.

## Configuration

`DJANGO_SECRET_KEY`, `DJANGO_DEBUG`, and `DJANGO_ALLOWED_HOSTS` are read from
the environment (see `internweb/settings.py`); sensible development defaults
are used if they're unset.
