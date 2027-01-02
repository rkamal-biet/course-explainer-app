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
- **Course data** is the in-memory `courses` list of `Course` objects in `src/models.py`. Courses have no `id` field, while URLs use 1-based ids (`/course/1` to `/course/4`), and `<course_id>` reaches the view as a string.
- **Video data** is the in-memory `videos` list of `Video` objects in `src/models.py`, shown at `/videos`. Entries store the YouTube video ID, not the full URL. Tests patch `views.videos` so they do not depend on the real list.
- **Templates** should extend `layout.html` and fill its `title` and `content` blocks.

## Add Unit Tests
- whenever you add any changes add unit tests and run and make sure the tests passes.

## Verify Changes with Playwright (MANDATORY)

**After implementing any new feature, you MUST:**

1. Start the Flask application (if not already running) using `python src/app.py`
2. Use the Playwright MCP tool to connect to the application at `http://127.0.0.1:5000`
3. Navigate to and interact with the new feature to verify it works correctly
4. Take a screenshot of the working feature
5. Save the screenshot in the `test-output/` folder with a descriptive filename (e.g., `feature-name-verification-YYYY-MM-DD.png`)

This step ensures that all features are visually verified and provides documentation of the working state of the application.