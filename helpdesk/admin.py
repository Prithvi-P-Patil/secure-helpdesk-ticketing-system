from flask import (
    Blueprint, flash, g, redirect, render_template, request, url_for
)

from helpdesk.auth import admin_required
from helpdesk.db import get_db

bp = Blueprint('admin', __name__, url_prefix='/admin')

ROLES = ('user', 'admin')


@bp.route('/users', methods=('GET', 'POST'))
@admin_required
def users():
    db = get_db()

    if request.method == 'POST':
        user_id = request.form.get('user_id', type=int)
        role = request.form.get('role')
        error = None

        if user_id is None:
            error = 'User is required.'
        elif role not in ROLES:
            error = 'Invalid role.'
        elif user_id == g.user['id'] and role != 'admin':
            error = 'You cannot remove your own admin role.'

        if error is not None:
            flash(error)
        else:
            db.execute('UPDATE user SET role = ? WHERE id = ?', (role, user_id))
            db.commit()
            flash('User updated.')
            return redirect(url_for('admin.users'))

    users = db.execute(
        'SELECT id, username, role FROM user ORDER BY username'
    ).fetchall()
    return render_template('admin/users.html', users=users, roles=ROLES)
