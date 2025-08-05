# 📝 Django Blog Project

A minimal yet functional Blog application built with Django.  
You can create posts, view them, update, and delete.

---

## 🚀 Features

- 🆕 Create a new blog post
- 👀 View a list of all blog posts
- ✏️ Edit individual blog entries
- ❌ Delete posts with confirmation
- 🎨 Clean, minimalistic UI styled with CSS

---

## 🖼️ Screenshots

### 🔹 Main Page (List of Posts)
![Main Page](screenshots/main.png)

### 🔹 Detail Page
![Detail Page](screenshots/detail.png)

### 🔹 Create New Post
![Create Page](screenshots/create.png)

### 🔹 Update Page
![Update Page](screenshots/edit.png)

### 🔹 Delete Confirmation
![Delete Page](screenshots/delete.png)

---

## ⚙️ Installation & Run

1. Clone the repository:

```bash

     git clone git@github.com:YourUsername/Blog_Project.git
```
   
2. Navigate to the project directory:

```bash

     cd Blog_Project
```
   
3. Create and activate a virtual environment:

```bash

     python3 -m venv venv
   source venv/bin/activate     # On Linux/macOS
   venv\Scripts\activate        # On Windows
```

4. Install dependencies:

```bash

     pip install -r requirements.txt
```

5. Run migrations:

```bash

     python manage.py migrate
```

6. Start the development server:

```bash

     python manage.py runserver
```
   
7. Open in browser:

   [http://127.0.0.1:8000/](http://127.0.0.1:8000/)

---

## 🧩 Tech Stack

- Python 3.8+
- Django 5.2.3
- SQLite3 (default)

---

## 📌 Future Improvements

- Add user login/registration
- Add tags or categories for posts
- Pagination and search features
- Rich text formatting (e.g., Markdown)

---

## ✨ Author

Yahor Miarzlou (MeloRegon)  
[GitHub Profile](https://github.com/MeloRegon)