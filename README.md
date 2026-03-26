# 🚀 Auth Rest API

An advanced, fully-featured Django Rest Framework (DRF) application integrating session-based SimpleJWT authentication with customizable API Tokens for precise endpoint access control. The project also features a beautiful, glassmorphism-inspired Vanilla CSS & JS frontend to provide an interactive dashboard out-of-the-box.

---

## ✨ Features

- **Custom User Model**: Out-of-the-box email-based login system (replacing default Django usernames).
- **JWT Authentication**: Secure and lightweight 15-minute access token lifespan powered by `djangorestframework-simplejwt`.
- **Custom API Tokens**: Dedicated `APIToken` models linked to users, offering customizable expiration dates (or permanent tokens) to securely protect specific API actions.
- **Premium Frontend Dashboard**:
  - Live data viewing landing page.
  - Interactive JWT-powered login portal.
  - Dashboard panel showing Invoices, API Token management UI, and seamless Add Data modals.
- **Calculated Read-only Fields**: Intelligent backend logic to automatically calculate and save numerical data (`total_amount`).

---

## 📂 Project Structure

```text
auth_rest_api/
├── api/                   # Core application handling API data models
│   ├── models.py          # Contains Invoice and APIToken models
│   ├── serializers.py     # DRF serializers for API endpoints
│   ├── views.py           # Viewsets handling API logic
│   ├── urls.py            # API routing configuration
│   └── authentication.py  # Custom ApiToken authentication class
├── core/                  # Foundational app for user management
│   ├── models.py          # CustomUser model configured for email login
│   └── views.py           # Django Template routing for the frontend
├── auth_rest_api/         # Main Django settings and routing
│   ├── settings.py        # Configured for CORS, DRF, and template paths
│   └── urls.py            # Master URL dispatcher 
├── static/                
│   ├── css/style.css      # Vanilla CSS Glassmorphism aesthetic system
│   └── js/main.js         # JWT Fetch interceptors and base JS utils
├── templates/             # Premium HTML structures
│   ├── base.html          # Root template layout 
│   ├── index.html         # Landing page displaying public invoices
│   ├── login.html         # Secure login screen
│   └── dashboard.html     # Feature-rich protected interactive dashboard
├── db.sqlite3             # Default populated SQLite database
└── manage.py              # Django execution script
```

---

## 🗄️ Database Models

### `Invoice` 
Stores all business-level invoice information.
- `invoice_no` (CharField)
- `customer_name` (CharField)
- `item_name` (CharField)
- `item_qty` (DecimalField)
- `item_rate` (DecimalField)
- `total_amount` (DecimalField - Auto Calculated upon insertion)
- `created_at` (DateTimeField)

### `APIToken`
Controls access parameters for specific endpoints, generated within the user dashboard.
- `key` (CharField - Hex string generation default)
- `user` (ForeignKey -> CustomUser)
- `expires_at` (DateTimeField - Nullable for permanent lifespan)
- `is_active` (BooleanField)
- `created_at` (DateTimeField)

---

## 🌐 API Endpoints

| Method | Endpoint | Protection Level | Purpose |
| ------ | -------- | ---------------- | ------- |
| `POST` | `/api/token/` | Public | Provide Email & Password to retrieve JWT `access` and `refresh` tokens. |
| `POST` | `/api/token/refresh/` | Public | Submit `refresh` token to get a new `access` token. |
| `GET`  | `/api/invoices/` | Public | Fetch all existing invoices in descending order. |
| `POST` | `/api/invoices/` | **Custom ApiToken** | Needs custom `Authorization: ApiToken <key>` header to create a new invoice array. |
| `GET` / `POST` / `PATCH` | `/api/manage-tokens/` | **JWT Auth** | Dashboard endpoints. Managed via standard `Authorization: Bearer <access>` header. |

---

## 🛠️ Usage & Local Setup

### 1. Enable Virtual Environment
Before starting, ensure you have enabled your dedicated virtual environment:
```bash
source /home/om-pandey/Documents/venv/bin/activate
```

### 2. Run the Development Server
Because everything (migrations, superusers) has already been established, simply launch the backend server:
```bash
python manage.py runserver 8000
```
*(Note: I am already running the server for you in the background! If it says the port is already in use, you can safely browse to `http://localhost:8000/` without needing to start another instance).*

### 3. Open the App & Login
Navigate to `http://localhost:8000/`.
- Use the **Login** UI.
- Superuser Credentials generated:
  - **Email:** `admin@admin.com`
  - **Password:** `admin`

Explore the dashboard, manage API tokens, and interact securely!
