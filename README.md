# Student Event Registration System API

A secure, thread-safe REST API built using Python, Django, and Django REST Framework to manage university campus event configurations and process concurrent user registrations without data duplication. This project serves as the culmination of Laboratory Activities 06, 07, and 08 for **Application Development and Emerging Technologies**.

## 🛠️ Features Implemented
- **Event Discovery API (`GET /api/events/`):** Fetches and displays a structured list array of active campus summits from the SQLite database.
- **Registration Pipeline (`POST /api/registrations/`):** Accepts structured JSON elements (`user_id` and `event_id`) to dynamically commit relational transaction rows.
- **Programmatic Validation defenses:** Intercepts incoming client data payloads to seamlessly block duplicate registration entries before a database execution write.

## 🗂️ Tech Stack
- **Language Platform:** Python 3.x
- **Web Framework:** Django 5.x & Django REST Framework
- **Database Engine:** SQLite 3
- **Testing Environment:** Postman Client

## 🚀 Setup and Installation Instructions

Follow these clear steps to clone, configure, and initialize the system interface environment locally:

### 1. Clone the Workspace Repository
```bash
git clone <PASTE_YOUR_GITHUB_REPOSITORY_URL_HERE>
cd <YOUR_REPOSITORY_FOLDER_NAME>
