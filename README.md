# Smart Inventory and Stock Management System

## Project Overview
The Smart Inventory and Stock Management System is a web-based application developed using Python Flask and SQLite. It helps businesses manage products, monitor stock levels, record sales, and view inventory reports through a simple dashboard.

## Features
- Dashboard with inventory statistics.
- Add, edit, delete, and view products.
- Search products by name or category.
- Add and remove product stock.
- Low-stock alerts.
- Record sales and automatically update stock.
- View sales history.
- Generate basic sales reports.

## Technologies Used
- **Frontend:** HTML, CSS, Bootstrap
- **Backend:** Python, Flask
- **Database:** SQLite
- **Tools:** Visual Studio Code, Git, GitHub

## Project Structure
```text
Smart-Inventory-Management-System/
│
├── static/
│   └── css/
│       └── style.css
│
├── templates/
│   ├── index.html
│   ├── products.html
│   ├── edit_product.html
│   ├── low_stock.html
│   ├── sales.html
│   └── reports.html
│
├── app.py
├── database.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation and Setup

### 1. Clone the Repository
```bash
git clone https://github.com/bhavanaellandula/Smart-Inventory-Management-System.git
```

### 2. Open the Project Folder
```bash
cd Smart-Inventory-Management-System
```

### 3. Create a Virtual Environment
```bash
python -m venv venv
```

### 4. Activate the Virtual Environment
For Windows PowerShell:
```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install Dependencies
```bash
pip install -r requirements.txt
```

### 6. Initialize the Database
```bash
python database.py
```

### 7. Run the Application
```bash
python app.py
```

Open your browser and visit:
```text
http://127.0.0.1:5000
```

## Project Objective
The main objective of this project is to simplify inventory operations, reduce manual stock management, monitor product availability, and maintain accurate sales records.

## Author
Developed as a Python Flask full-stack web development project.

## Application Screenshots

### Dashboard
![Dashboard](screenshots/dashboard.png)

### Product Management
![Products](screenshots/products.png)

### Sales Management
![Sales](screenshots/sales.png)

### Reports
![Reports](screenshots/reports.png)