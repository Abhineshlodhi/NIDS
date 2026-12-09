🛡️ Network Intrusion Detection System (NIDS)

"Python" (https://img.shields.io/badge/Python-3.10+-blue.svg)
"Django" (https://img.shields.io/badge/Django-4.2-green.svg)
"Scikit-Learn" (https://img.shields.io/badge/Machine%20Learning-Scikit--Learn-orange.svg)
"Database" (https://img.shields.io/badge/Database-MySQL-blue.svg)

📌 Overview

The Network Intrusion Detection System (NIDS) is a web-based security application that uses Machine Learning to identify potentially malicious network traffic.

The system captures network traffic, extracts relevant traffic features, and stores the collected data for further processing. The stored traffic data is then passed to a trained Machine Learning model, which classifies the traffic as benign or potentially malicious.

The prediction results are displayed through an interactive web dashboard, allowing users to monitor traffic classifications, review security alerts, and analyze network activity.

The application is built using Python, Django, Scikit-learn, and MySQL, with Bootstrap and Chart.js for the frontend and data visualization.

✨ Key Features

- 📡 Network Traffic Capture: Collects network traffic and extracts relevant packet and flow-level information.
- 💾 Traffic Data Storage: Stores captured traffic records for further processing and analysis.
- 🤖 Machine Learning-Based Detection: Uses trained Scikit-learn models to classify network traffic.
- 📊 Interactive Dashboard: Displays prediction results, traffic distribution, and attack statistics using Chart.js.
- 🚨 Security Alert Management: Records detected threats and provides alert management functionality.
- 📑 Automated Reporting: Generates PDF reports containing analysis results.
- 🔐 Role-Based Access Control: Provides secure authentication and role-based access for different users.
- ⚙️ Admin Panel: Supports user and application management through Django Admin.

🔄 System Workflow

1. Traffic Capture: Network traffic is collected using the traffic capture component.
2. Feature Extraction: Relevant network features are extracted from the captured traffic.
3. Data Storage: Extracted traffic records are stored for processing.
4. ML Prediction: The stored data is passed to a trained Machine Learning model.
5. Traffic Classification: The model predicts whether the traffic is benign or malicious.
6. Dashboard Visualization: Prediction results and traffic statistics are presented on the web dashboard.

🛠️ Technology Stack

Category| Technologies
Programming Language| Python
Backend Framework| Django 4.2
Machine Learning| Scikit-learn
Data Processing| Pandas, NumPy
Model Serialization| Joblib
Database| MySQL
Frontend| HTML5, CSS3, Bootstrap 5
Data Visualization| Chart.js
Network Processing| Scapy
PDF Reporting| xhtml2pdf

🧠 Machine Learning

The system uses supervised Machine Learning models trained using the CICIDS2017 dataset.

The trained model processes extracted network traffic features and predicts the traffic category.

Machine Learning libraries used:

- Scikit-learn
- Pandas
- NumPy
- Joblib

🚀 Installation & Setup

Prerequisites

- Python 3.10+
- MySQL Server
- Git

1. Clone the Repository

git clone https://github.com/Abhineshlodhi/NIDS.git
cd NIDS

2. Create a Virtual Environment

python -m venv nids_env

Activate the environment:

Windows

nids_env\Scripts\activate

Linux / macOS

source nids_env/bin/activate

3. Install Dependencies

pip install -r rqrmnts.txt

4. Configure Environment Variables

Create a ".env" file inside the "nids_backend/" directory.

DEBUG=True
SECRET_KEY=your-secret-key
DATABASE_NAME=nids_db
DATABASE_USER=root
DATABASE_PASSWORD=your_password
DATABASE_HOST=localhost
DATABASE_PORT=3306

5. Database Setup

Create the MySQL database and run migrations:

python manage.py makemigrations
python manage.py migrate

6. Register Machine Learning Models

python manage.py register_models

7. Create Superuser

python manage.py createsuperuser

8. Run the Application

python manage.py runserver

Open the application in your browser:

http://127.0.0.1:8000/

📂 Project Structure

NIDS/
├── adminpanel/          # Administration functionality
├── alerts/              # Security alert management
├── authentication/      # User authentication and RBAC
├── dashboard/           # Dashboard and visualizations
├── detection/           # Traffic detection and processing
├── ml_engine/           # ML models and prediction logic
├── nids_backend/        # Django project settings
├── reports/             # PDF report generation
├── templates/           # HTML templates
├── manage.py            # Django management utility
└── README.md            # Project documentation

🎯 Project Objective

The objective of this project is to develop a Machine Learning-based network intrusion detection application that processes captured network traffic, identifies potentially malicious activities, and presents prediction results through a centralized web dashboard.

🤝 Contributing

Contributions, suggestions, and improvements are welcome. Feel free to fork the repository and submit a pull request.

