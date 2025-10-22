
# 📋 AdvancePro: Advanced Project Management System

**Author:** Marjory Marquez

**AdvancePro** is a modern, real-time Kanban-style project management tool designed for agile teams. It provides a seamless drag-and-drop interface and instantaneous updates across all connected clients.

## 🚀 Project Overview

| Aspect | Detail |
| :--- | :--- |
| **Concept** | Real-time, Drag-and-Drop Task Management (Kanban) |
| **Backend** | Python (Django, Django REST Framework, Django Channels) |
| **Frontend** | React, TypeScript, Vite |
| **Real-time** | WebSockets via Django Channels (using Redis) |
| **Key Features** | Project/Task CRUD, User Assignment, Live Task Movement |

---

## 🎯 Purpose and Case Study

The primary goal of **AdvancePro** is to enhance team efficiency by ensuring **data synchronization** is instant. This eliminates the confusion and manual refreshes common in older project systems.

**Case Study:** The **Synergy Development Team** adopted AdvancePro to solve their stale data and complex UI issues. By using the **real-time WebSocket updates** and the **simple Drag-and-Drop interface**, they reduced coordination time by **30%** and gained immediate visibility into task status and priority, leading to smoother workflow execution.

---

## 📂 Project File Structure

The project is structured into two main services: `backend` (Django) and `frontend` (React).

```
AdvancePro/ ├── backend/ │ ├── core/ # Django Project settings and ASGI routing │ │ ├── asgi.py # Channels/WebSocket routing handler │ │ └── settings.py # Configuration for DRF, CORS, Channels │ ├── management/ # The core task management app │ │ ├── models.py # Defines Project, Board, and Task models │ │ ├── routing.py # WebSocket URL patterns │ │ └── consumers.py # Channels consumer logic (for real-time) │ └── venv/ # Python Virtual Environment (ignored by Git) │ ├── frontend/ │ ├── src/ │ │ ├── components/ # React components (ProjectBoard, TaskCard, etc.) │ │ ├── types/ # TypeScript interface definitions │ │ └── App.tsx # Main React application shell │ └── node_modules/ # Node Dependencies (ignored by Git) │ └── .gitignore # Specifies files and folders to exclude from Git
```

---

## 💻 Setup and Local Development

Follow these steps in your **Windows PowerShell** terminal to get both the backend and frontend services running.

### Prerequisites

1.  **Python 3.10+**
2.  **Node.js & npm**
3.  **Git**
4.  **Redis Server:** Must be installed and running locally on `127.0.0.1:6379` for Django Channels to function.
5.  **Visual Studio Code (VS Code)**

### 1. Backend Setup (PowerShell 1)

Navigate to the backend directory, activate the virtual environment, and prepare the database.

```powershell
# Navigate to backend
cd AdvancePro\backend

# Activate the environment
.\venv\Scripts\Activate.ps1

# --- Setup Dependencies & Database ---

# (Ensure you've installed required packages: pip install django djangorestframework django-channels channels-redis ...)

# Create database migration files
python manage.py makemigrations management

# Apply migrations
python manage.py migrate

# Create an administrator user
python manage.py createsuperuser

2. Run Backend (ASGI Server)

Keep the Redis server running, and start the Daphne server to handle both HTTP and WebSockets.
PowerShell

# (Must be inside the venv: .\venv\Scripts\Activate.ps1)
daphne core.asgi:application -b 127.0.0.1 -p 8000
# Backend API/WebSockets: http://localhost:8000

3. Frontend Setup (PowerShell 2)

Open a separate PowerShell window to run the React application.
PowerShell

# Navigate to frontend
cd AdvancePro\frontend

# Install Node dependencies (if not already done)
npm install

# Start the React development server
npm run dev
# Frontend UI: http://localhost:5173 (or similar port)