from flask import (
    Blueprint, flash, g, redirect, render_template, request, url_for
)
from werkzeug.exceptions import abort

from helpdesk.auth import login_required
from helpdesk.db import get_db

bp = Blueprint('tickets', __name__)

STATUSES = ('Open', 'Closed')


def get_ticket(id, check_owner=True):
    ticket = get_db().execute(
        'SELECT t.id, subject, description, status, created, updated,'
        ' created_by, u.username'
        ' FROM ticket t JOIN user u ON t.created_by = u.id'
        ' WHERE t.id = ?',
        (id,),
    ).fetchone()

    if ticket is None:
        abort(404)

    is_admin = g.user is not None and g.user['role'] == 'admin'
    if check_owner and not is_admin and ticket['created_by'] != g.user['id']:
        abort(403)

    return ticket


@bp.route('/')
def index():
    if g.user is None:
        return render_template('welcome.html')

    db = get_db()
    if g.user['role'] == 'admin':
        tickets = db.execute(
            'SELECT t.id, subject, description, status, created,'
            ' created_by, u.username'
            ' FROM ticket t JOIN user u ON t.created_by = u.id'
            ' ORDER BY created DESC'
        ).fetchall()
    else:
        tickets = db.execute(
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
            flash('Ticket created.')
            return redirect(url_for('tickets.index'))

    return render_template('tickets/form.html', ticket=None)


@bp.route('/<int:id>/update', methods=('GET', 'POST'))
@login_required
def update(id):
    ticket = get_ticket(id)
    is_admin = g.user['role'] == 'admin'

    if request.method == 'POST':
        subject = request.form['subject'].strip()
        description = request.form['description'].strip()
        status = request.form.get('status', ticket['status'])
        error = None

        if not subject:
            error = 'Subject is required.'
        elif not description:
            error = 'Description is required.'
        elif is_admin and status not in STATUSES:
            error = 'Invalid status.'
        elif not is_admin:
            status = ticket['status']

        if error is not None:
            flash(error)
        else:
            db = get_db()
            db.execute(
                'UPDATE ticket SET subject = ?, description = ?,'
                ' status = ?, updated = CURRENT_TIMESTAMP WHERE id = ?',
                (subject, description, status, id),
            )
            db.commit()
            flash('Ticket updated.')
            return redirect(url_for('tickets.index'))

    return render_template(
        'tickets/form.html',
        ticket=ticket,
        statuses=STATUSES,
        is_admin=is_admin,
    )


@bp.route('/<int:id>/delete', methods=('POST',))
@login_required
def delete(id):
    get_ticket(id)
    db = get_db()
    db.execute('DELETE FROM ticket WHERE id = ?', (id,))
    db.commit()
    flash('Ticket deleted.')
    return redirect(url_for('tickets.index'))
