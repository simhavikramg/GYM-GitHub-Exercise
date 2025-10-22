# OctoFit Tracker

The OctoFit Tracker is a fitness application designed to help users track their activities, manage teams, and receive personalized workout suggestions. The application includes features such as user authentication, activity logging, team management, and a competitive leaderboard.

## Project Structure

The project is organized into two main directories: `backend` and `frontend`.

### Backend

The backend is built using Django and includes the following components:

- **venv/**: The virtual environment for the backend.
- **manage.py**: Command-line utility for administrative tasks.
- **requirements.txt**: Lists the required Python packages for the project.
- **octofit_tracker/**: The main Django application directory containing:
  - `__init__.py`: Marks the directory as a Python package.
  - `asgi.py`: ASGI configuration for the Django application.
  - `settings.py`: Settings and configuration for the Django application.
  - `urls.py`: URL patterns for the Django application.
  - `wsgi.py`: WSGI configuration for the Django application.
- **apps/**: Contains individual apps for accounts, activities, and teams, each with their own models, views, serializers, and URL patterns.

### Frontend

The frontend is built using React and includes the following components:

- **src/**: Contains the main application files:
  - `App.tsx`: The main component of the frontend application.
  - `index.tsx`: The entry point for the React application.
  - `components/`: Directory for additional React components.
- **package.json**: Lists the dependencies and scripts for the frontend application.
- **tsconfig.json**: Configuration file for TypeScript.

## Features

- **User Authentication**: Users can create profiles and log in to track their activities.
- **Activity Logging**: Users can log and track their fitness activities.
- **Team Management**: Users can create and manage teams for group activities.
- **Competitive Leaderboard**: Users can compete with others and view their rankings.
- **Personalized Workout Suggestions**: Users receive tailored workout recommendations based on their activity history.

## Getting Started

To get started with the OctoFit Tracker project, follow these steps:

1. Clone the repository.
2. Navigate to the `backend` directory and create a virtual environment:
   ```
   python3 -m venv venv
   ```
3. Activate the virtual environment:
   ```
   source venv/bin/activate
   ```
4. Install the required packages:
   ```
   pip install -r requirements.txt
   ```
5. Run the Django server:
   ```
   python manage.py runserver
   ```

## Contributing

Contributions are welcome! Please open an issue or submit a pull request for any improvements or features you'd like to add.

## License

This project is licensed under the MIT License. See the LICENSE file for details.