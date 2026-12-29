# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Commands

Run from the repository root with the virtualenv active (`venv\Scripts\activate` on Windows, `source venv/bin/activate` elsewhere).

```
uv pip install -r requirements.txt                              # install dependencies
python src/app.py                                               # dev server (debug) at http://127.0.0.1:5000
python -m unittest discover -s tests                            # all tests
python -m unittest tests.test_app.AppTestCase.test_index        # single test
```

No linter or build step is configured. `gunicorn` is in `requirements.txt` but does not run on Windows.

## Architecture

Small server-rendered Flask app with no database.

- **Imports are relative to `src/`, not the repo root.** `src` is not a package: `app.py` does `from views import ...`, which works because `python src/app.py` puts `src/` on the path. Tests insert `src/` into `sys.path` themselves. Do not write `from src.views import ...`.
- **Routes are registered centrally in `src/app.py`** with `app.add_url_rule(...)`, not decorators. `src/views.py` holds plain functions and does not import `app`, which avoids a circular import. A new page needs a view function plus an `add_url_rule` line; the endpoint name is what templates pass to `url_for`.
- **Course data** is the in-memory `courses` list of `Course` objects in `src/models.py`. Courses have no `id` field, while URLs use 1-based ids (`/course/1` to `/course/3`), and `<course_id>` reaches the view as a string.
- **Templates** should extend `layout.html` and fill its `title` and `content` blocks.

## Known incomplete areas

This is a starter template, and some pieces are not wired together yet:

- `views.py` never uses `models.py`. The `course` view passes only `course_id`, but `course.html` needs a `course` object, so `/course/<id>` returns a 500 and **`test_course` fails** for that reason, independent of your changes.
- `course.html` loops over `course.topics`, which `Course` does not define.
- `index.html` hardcodes three course links instead of using `courses`, and it `include`s `layout.html` rather than extending it, which nests full HTML documents. `course.html` extends the layout but also has its own `<html>`/`<head>` markup around the `extends` tag; that markup (including `{{ course.title }}`) is still evaluated.

Remove entries from this list as they are fixed.

## Add Unit Tests
- whenever you add any changes add unit tests and run and make sure the tests passes.