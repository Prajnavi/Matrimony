# Matrimony -Match Maker- Find Your Perfect Life Partner

A Django-based Matrimony Web Application that helps users create matrimonial profiles, discover potential partners, connect with other users, and manage their partner preferences in a simple and user-friendly platform.

## Project Overview

Matrimony is a web application developed using Python and Django that provides a platform for users to find suitable life partners based on their personal information and preferences.

The application allows users to register, create matrimonial profiles, browse other profiles, express interest in potential partners, and manage profile visibility.

It also provides features such as partner preference management, recommended matches, profile blocking, and profile reporting to improve the user experience and safety.

## Features

### 1. User Authentication
- User registration with personal details.
- Secure login and logout functionality.
- Custom user model with additional fields.
- User account information management.
- Password change functionality (reset and forget passowrd).

### 2. User Profile Management
- Create and manage user accounts.
- Upload and update profile pictures.
- Edit personal information.
- View personal profile details.
- Update account information.

### 3. Matrimonial Profile Management
- Create a matrimonial profile.
- Update matrimonial profile information.
- Add religion, caste, height, marital status, education, occupation, annual income, city, state, and personal description.
- Activate or deactivate matrimonial profile visibility.

### 4. Browse Profiles
- View other matrimonial profiles.
- Search and filter profiles.
- Filter profiles based on gender, religion, city, and marital status.
- View detailed information about other profiles.

### 5. Interest Management
- Send interest to other users.
- View received interests.
- View sent interests.
- Accept or reject received interests.
- Track interest status.

### 6. Partner Preferences
- Set preferred minimum and maximum age.
- Select preferred gender.
- Specify preferred religion.
- Choose preferred marital status.
- Enter preferred city.
- Update saved partner preferences.

### 7. Recommended Matches
- Find profiles based on saved partner preferences.
- Filter profiles according to age range and selected preferences.
- Display matching profile details.
- View recommended profiles.

### 8. Block User
- Block unwanted users.
- View blocked users.
- Unblock previously blocked users.
- Prevent blocked users from interacting through profile browsing and interest features.

### 9. Report Profile
- Report suspicious or inappropriate profiles.
- Select a report reason.
- Provide additional details.
- Store reports for administrative review.

### 10. Dashboard
- View matrimonial profile information.
- Access profile browsing and connection features.
- View interest-related information and dashboard statistics.

## Technologies Used

| Technology            | Purpose                          |
|-----------------------|----------------------------------|
| Python                | Backend programming              |
| Django                | Web application framework        |
| Django ORM            | Database operations              |
| SQLite                | Database storage                 |
| HTML5                 | Web page structure               |
| CSS3                  | Styling and responsive design    |
| Django Templates      | Dynamic page rendering           |
| Django Authentication | User authentication and sessions |
| Pillow                | Profile image handling           |
| Git                   | Version control                  |
| GitHub                | Source code hosting              |

## Project Structure
```
Matrimony/
│
├── matrimony/
│   ├── authen/
│   │   ├── models.py
│   │   ├── forms.py
│   │   ├── views.py
│   │   ├── urls.py
│   │   └── templates/
│   │
│   ├── user_profile/
│   │   ├── models.py
│   │   ├── forms.py
│   │   ├── views.py
│   │   └── urls.py
│   │
│   ├── dashboard/
│   │   ├── views.py
│   │   ├── urls.py
│   │   └── templates/
│   │
│   ├── connections/
│   │   ├── models.py
│   │   ├── forms.py
│   │   ├── views.py
│   │   ├── urls.py
│   │   ├── migrations/
│   │   └── templates/
│   │
│   ├── matrimony/
│   │   ├── settings.py
│   │   ├── urls.py
│   │   ├── asgi.py
│   │   └── wsgi.py
│   │
│   ├── templates/
│   ├── static/
│   │   └── css/
│   ├── media/
│   ├── db.sqlite3
│   └── manage.py
│
├── README.md
└── .gitignore
```

## Getting Started

Follow these steps to run the project locally.

### Prerequisites

- Python 3.10 or later compatible with your Django version
- pip
- Git
- Code editor such as Visual Studio Code

### 1. Clone the Repository

```bash
git clone https://github.com/Prajnavi/Matrimony
```

Navigate into the project:

```bash
cd Matrimony
```

### 2. Create a Virtual Environment

```bash
python -m venv myenv
```

### 3. Activate the Virtual Environment

For Windows:

```bash
myenv\Scripts\activate
```

For macOS/Linux:

```bash
source myenv/bin/activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Navigate to the Django Project

```bash
cd matrimony
```

### 6. Apply Database Migrations

```bash
python manage.py migrate
```

### 7. Create a Superuser

```bash
python manage.py createsuperuser
```

Follow the instructions to create an administrator account.

### 8. Run the Development Server

```bash
python manage.py runserver
```

Open the application in your browser:

http://127.0.0.1:8000/

Admin Panel:

http://127.0.0.1:8000/admin/

## Database

The application uses SQLite as its database.

Django ORM is used to manage application data, including:

- User accounts
- Profile images
- Matrimonial profiles
- Partner preferences
- Interests
- Blocked users
- Profile reports

Database migrations are maintained within the respective Django apps.

## Security and Privacy

- Authentication is required for protected application features.
- Users can manage their own profile information.
- Users can block unwanted profiles.
- Profile reporting supports community safety.
- Profile visibility can be controlled through activation and deactivation.

For production deployment, configure environment variables, secure settings, HTTPS, and an appropriate production database.

## Project Objective

The objective of this project is to develop a user-friendly matrimonial platform that allows users to create profiles, discover compatible partners, and manage their interactions through a structured and secure web application.

## Author

*Note : Developed as a Python Django Full Stack Web Application Project.*

Name : Prajnavi
Email : prajnavimuniyal@gmail.com
Portfolio : https://prajnavi-portfolio.netlify.app

## 📄 License

This project is intended for educational and portfolio purposes.
