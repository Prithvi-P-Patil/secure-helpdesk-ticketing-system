# Three major security features

## 1. Ticket ownership (403)

Only the owner or an admin can edit or delete a ticket.  
In `helpdesk/tickets.py`, `get_ticket()` checks `created_by` against `g.user['id']` and returns 403 if it does not match.

Test: log in as bob and open another user’s update URL.  
Result: Forbidden. Screenshot: `evidence/27-bob-403-edit-others-ticket.png`

## 2. XSS defence

Ticket text is shown with Jinja `{{ ... }}`, so HTML is escaped.

Test: create a ticket with body `<script>alert('XSS')</script>`.  
Result: text only, no alert. Screenshot: `evidence/23-xss-escaped-as-text.png`

## 3. Login required

Create, update and delete use `@login_required`.

Test: log out and open `/create`.  
Result: redirect to login. Screenshot: `evidence/31-logout-create-redirects-login.png`

## Other controls

- Password hashing with Werkzeug
- SQL placeholders (`?`)
- Admin-only routes with `@admin_required`
- Form validation and flash messages for empty or invalid input
