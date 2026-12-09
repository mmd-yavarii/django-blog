# MyBlog

A simple blog application built with Python and Django.

## Features

### Authentication

- Sign up, login and logout
- Forgot password and change password
- send rest password email
- Edit user information

### Admin Panel

- Customized Django admin panel
- Custom admin actions
- Admin messages and alerts

### Posts

- Add, view, update and delete posts
- Upload and manage post images
- Like and comment on posts
- Filter posts by category
- Search posts using query strings

## Demo Admin Account

Use these credentials to explore the application:

- Username: `admin_admin`
- Password: `1234`

**Note:** These are demo credentials. Change them before public deployment.

## Run Locally

```bash
python -m venv venv
source venv/bin/activate
pip install django pillow
python manage.py migrate
python manage.py runserver
```
