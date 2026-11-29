# NAU Smart Library

A web-based library management system built with Django.

## How to run it on your computer

1. Install Python and Git.
2. Download the project:
   git clone https://github.com/Mi18chael-angelo/nau_library.git
   cd nau_library
3. Create and switch on a virtual environment:
   py -m venv venv
   venv\Scripts\activate
4. Install the requirements:
   pip install -r requirements.txt
5. Create the database tables:
   python manage.py migrate
6. Create your own admin login:
   python manage.py createsuperuser
7. Start the server:
   python manage.py runserver
8. Open http://127.0.0.1:8000 in your browser.

## Pages

- /admin : admin site
- /books/ : book list
- /reservations/ : my reservations
- /reports/ : reports dashboard (admin only)

## Working together

Before you start work, get the latest changes:
   git pull
After you finish, save and share your work:
   git add .
   git commit -m "describe what you did"
   git push