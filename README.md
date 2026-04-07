# Smart Study Performance Predictor

An end-to-end Machine Learning project that predicts student academic performance using study habits and lifestyle factors.  
The system analyzes parameters such as **study hours, sleep hours, attendance, and previous scores** to estimate the final exam score.

This project demonstrates the complete **ML pipeline including data preprocessing, visualization, model training, evaluation, and deployment using Flask.**

---

## 📊 Dataset

Dataset used: **StudentPerformanceFactors.csv**

The dataset includes features affecting student performance such as:

- Study Hours
- Sleep Hours
- Attendance
- Previous Exam Scores
- Motivation Level
- Extracurricular Activities
- Parental Education Level
- Internet Access
- Tutoring Sessions

These factors help train the model to predict student exam scores.

---

## ⚙️ Machine Learning Workflow

The project follows a full ML pipeline:

1. Data Loading
2. Data Cleaning
3. Exploratory Data Analysis
4. Feature Selection
5. Model Training
6. Model Evaluation
7. Model Saving
8. Deployment with Flask

---

## 🤖 Machine Learning Models

The following models were explored:

- **Linear Regression**
- **Random Forest Regression**

Random Forest performed better because it captures complex relationships between features.

### Evaluation Metrics

- Mean Absolute Error (MAE)
- Mean Squared Error (MSE)
- R² Score

---

## 🌐 Flask Web Application

A simple web interface allows users to input student details and receive predictions.

### User Inputs

- Study Hours
- Sleep Hours
- Attendance
- Previous Scores

The model processes these inputs and predicts the **expected exam score**.

---

## 📁 Project Structure

```
smart-study-performance-predictor
│
├── app.py
├── requirements.txt
├── regression_model.pkl
├── classification_model.pkl
├── StudentPerformanceFactors.csv
├── student_performance_analysis.ipynb
│
├── templates
│   └── index.html
│
├── static
│   └── style.css
│
└── README.md
```

---

## 🛠 Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Flask
- HTML
- CSS

---

## ▶️ How to Run the Project

### 1️⃣ Install dependencies

```bash
pip install -r requirements.txt
```

### 2️⃣ Run the Flask application

```bash
python app.py
```

### 3️⃣ Open in browser

```
http://127.0.0.1:5000
```

---

## ✨ Features

- Student performance prediction using ML
- Data visualization and analysis
- Random Forest regression model
- Interactive Flask web interface
- Complete end-to-end ML pipeline

---

## 🚀 Future Improvements

- Deploy the application on cloud platforms
- Add more student behavioral features
- Improve model accuracy using advanced algorithms
- Build an analytics dashboard

---

## 👨‍💻 Author

**Yashi Jain**

GitHub:  
https://github.com/yashijain22
