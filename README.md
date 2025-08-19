
# Social Media Content Scheduler (Django + DRF + Celery + Redis)

## 📌 Overview
This project is a **Social Media Content Scheduler** built with **Django REST Framework (DRF)**.  
It allows users to schedule posts for different social media platforms, manage categories, and assign tags.  
The scheduling is handled by **Celery** with **Redis** as the message broker.

---

## 🚀 Features
- User authentication and account management  
- Connect multiple **social media accounts** (e.g., Twitter, Facebook, LinkedIn)  
- Create, update, and delete posts  
- Schedule posts for future publishing  
- Organize posts by **categories** and **tags**  
- Background task management with **Celery + Redis**  
- Periodic tasks with **django-celery-beat**  

---

## 🛠 Tech Stack
- **Backend**: Django, Django REST Framework  
- **Task Queue**: Celery  
- **Broker**: Redis  
- **Database**: PostgreSQL / SQLite  
- **API Testing**: Postman  

---

## ⚙️ Installation

### 1️⃣ Clone the Repository
```bash
git clone https://github.com/zainchodry/social-media-scheduler-drf.git
cd social-media-scheduler-drf
```

### 2️⃣ Create Virtual Environment & Install Dependencies
```bash
python3 -m venv venv
source venv/bin/activate   # On Linux/Mac
venv\Scripts\activate    # On Windows

pip install -r requirements.txt
```

### 3️⃣ Setup Database
```bash
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser
```

### 4️⃣ Run Redis (in a separate terminal)
```bash
redis-server
```

### 5️⃣ Start Celery Worker (in a separate terminal)
```bash
celery -A social worker -l info
```

### 6️⃣ Start Celery Beat Scheduler (for periodic tasks)
```bash
celery -A social beat -l info
```

### 7️⃣ Run Django Server
```bash
python manage.py runserver
```

---

## 📡 API Endpoints

### 🔑 Authentication
- `POST /api/register/` → Register a new user  
- `POST /api/login/` → Login and get token  

### 👤 Social Accounts
- `GET /api/social-accounts/` → List all accounts  
- `POST /api/social-accounts/` → Add new account  

### 📝 Posts
- `GET /api/posts/` → List all posts  
- `POST /api/posts/` → Create a new post  
- `GET /api/posts/{id}/` → Retrieve a post  
- `PUT /api/posts/{id}/` → Update a post  
- `DELETE /api/posts/{id}/` → Delete a post  

### 🏷 Categories & Tags
- `GET /api/categories/` → List all categories  
- `POST /api/categories/` → Create category  
- `GET /api/tags/` → List all tags  
- `POST /api/tags/` → Create tag  

---

## 🎯 Example Post JSON
```json
{
  "id": 1,
  "content": "Hello World!",
  "image": null,
  "scheduled_time": "2025-08-20T15:00:00Z",
  "status": "SCHEDULED",
  "social_account": {
    "id": 1,
    "platform": "TWITTER",
    "account_name": "MyTwitter"
  },
  "category": {
    "id": 1,
    "name": "Marketing"
  },
  "tags": [
    {
      "id": 1,
      "name": "Promo"
    }
  ]
}
```

---

## 🎯 How Celery & Redis Work Here
1. When you schedule a post, it is saved with `status=SCHEDULED`.  
2. Celery checks scheduled tasks.  
3. At the correct time, Celery **publishes** the post automatically.  
4. Redis acts as the **message broker** between Django and Celery.  

---

## 🤝 Contributing
1. Fork the repo  
2. Create a feature branch  
3. Commit changes  
4. Push and create a Pull Request  

---

## 📜 License
This project is licensed under the MIT License.
