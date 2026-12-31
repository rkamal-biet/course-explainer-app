from flask import abort, render_template

from models import courses, videos


def index():
    return render_template('index.html')


def course(course_id):
    # URLs use 1-based ids that map to positions in the in-memory courses list.
    try:
        course_index = int(course_id) - 1
    except ValueError:
        abort(404)
    if not 0 <= course_index < len(courses):
        abort(404)
    return render_template('course.html', course=courses[course_index])


def videos_page():
    return render_template('videos.html', videos=videos)
