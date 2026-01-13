

# IP Tracking: Security and Analytics (Django)

## 📌 Project Overview

This project implements a **secure, scalable, and privacy-conscious IP tracking system** in Django.  
It demonstrates how IP data can be used responsibly for **security, analytics, and abuse prevention** using middleware, rate limiting, geolocation, and anomaly detection.

The implementation follows **ALX backend security requirements** and balances:
- Performance
- Security
- Legal & ethical considerations (GDPR/CCPA awareness)

---

## 🎯 Learning Objectives

By completing this project, the following concepts are demonstrated:

- Logging IP addresses using Django middleware
- Blocking malicious IPs
- Enriching logs with IP geolocation data
- Preventing abuse with rate limiting
- Detecting anomalous traffic patterns
- Using Celery for scheduled security tasks
- Designing scalable and audit-friendly security systems

---

## 🧱 Project Structure



alx-backend-security/
├── ip_tracking/
│   ├── management/
│   │   └── commands/
│   │       └── block_ip.py
│   ├── middleware.py
│   ├── models.py
│   ├── tasks.py
│   ├── views.py
│   └── migrations/
├── settings.py
├── manage.py
└── README.md



---

## ✅ Implemented Features

### **Task 0: Basic IP Logging**
- Logs:
  - IP address
  - Request path
  - Timestamp
- Implemented using Django middleware
- Stored in the `RequestLog` model

---

### **Task 1: IP Blacklisting**
- Blocks requests from known malicious IPs
- Returns **HTTP 403 Forbidden**
- IPs stored in `BlockedIP` model
- Custom Django management command:
  ```bash
  python manage.py block_ip <ip_address>


---

### **Task 2: IP Geolocation Analytics**

* Adds:

  * Country
  * City
* Uses the `ipgeolocation` library

  > Note: `django-ipgeolocation` does not exist on PyPI; `ipgeolocation` is used directly.
* Geolocation results cached for **24 hours** to reduce API calls
* Graceful failure handling if lookup fails

---

### **Task 3: Rate Limiting by IP**

* Prevents abuse of sensitive endpoints
* Implemented with `django-ratelimit`
* Limits:

  * **Anonymous users:** 5 requests/minute
  * **Authenticated users:** 10 requests/minute
* Returns **HTTP 429 Too Many Requests** when exceeded
* Applied to login and sensitive views

---

### **Task 4: Anomaly Detection**

* Detects suspicious behavior via a **Celery task**
* Runs **hourly**
* Flags IPs that:

  * Exceed **100 requests/hour**
  * Access sensitive paths (`/admin`, `/login`)
* Results stored in `SuspiciousIP` model with reasons

---

## 🧠 Models Summary

| Model          | Purpose                                 |
| -------------- | --------------------------------------- |
| `RequestLog`   | Stores request metadata and geolocation |
| `BlockedIP`    | Stores IPs denied access                |
| `SuspiciousIP` | Flags anomalous IP activity             |

---

## ⚙️ Technologies Used

* **Django**
* **Celery**
* **django-ratelimit**
* **ipgeolocation**
* **Django cache framework**
* **SQLite / PostgreSQL (DB-agnostic)**

---

## 🔐 Security & Privacy Considerations

* IP tracking is limited to security and analytics
* Geolocation data is cached, not repeatedly fetched
* No blanket region blocking (bias-aware)
* Design allows easy IP anonymization
* Ready for GDPR/CCPA compliance extensions

---

## 🚀 Setup Instructions

### Install dependencies

```bash
pip install -r requirements.txt
```

### Run migrations


python manage.py makemigrations
python manage.py migrate
```

### Start server


python manage.py runserver
```

---

## 🧪 Testing Tips

* Use `curl` or browser to generate requests
* Check logs via Django admin or shell
* Test rate limits by repeated POST requests
* Run anomaly task manually:

```bash
python manage.py shell
>>> from ip_tracking.tasks import detect_anomalous_ips
>>> detect_anomalous_ips()
```

---

## 📈 Possible Extensions

* Redis-backed caching and rate limiting
* Automatic blocking of suspicious IPs
* Admin dashboards with charts
* Log retention policies
* IP anonymization

---

## 🏁 Status

✅ All mandatory tasks completed
✅ Ready for **Manual QA Review**

---

## 👤 Author

**Pounds Michaels**
Backend Security & Django Development

```

---


