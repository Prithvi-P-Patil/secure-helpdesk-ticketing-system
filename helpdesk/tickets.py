from flask import (
    Blueprint, flash, g, redirect, render_template, request, url_for
)

from helpdesk.auth import login_required
from helpdesk.db import get_db

bp = Blueprint('tickets', __name__)


@bp.route('/')
def index():
    if g.user is None:
        return render_template('welcome.html')

    tickets = get_db().execute(
        'SELECT t.id, subject, description, status, created,'
        ' created_by, u.username'
        ' FROM ticket t JOIN user u ON t.created_by = u.id'
        ' WHERE t.created_by = ?'
        ' ORDER BY created DESC',
        (g.user['id'],),
    ).fetchall()

    return render_template('tickets/index.html', tickets=tickets)


@bp.route('/create', methods=('GET', 'POST'))
@login_required
def create():
    if request.method == 'POST':
        subject = request.form['subject'].strip()
        description = request.form['description'].strip()
        error = None

        if not subject:
            error = 'Subject is required.'
        elif not description:
            error = 'Description is required.'

        if error is not None:
            flash(error)
        else:
            db = get_db()
            db.execute(
                'INSERT INTO ticket (subject, description, created_by)'
                ' VALUES (?, ?, ?)',
                (subject, description, g.user['id']),
            )
            db.commit()
            return redirect(url_for('tickets.index'))

    return render_template('tickets/form.html')
