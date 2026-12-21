# Student Admission, Performance & Placement Analytics

## 1. Project Overview

The Student Admission, Performance & Placement Analytics project aims to analyse institutional student data using Python and data analytics techniques.

The project focuses on understanding student admission patterns, academic performance, attendance, placement outcomes and fee-related trends.

## 2. Business Problem

Educational institutions generate large volumes of student-related data. However, this information is often maintained in separate records, making it difficult to identify meaningful patterns and generate actionable insights.

This project aims to bring these datasets together and analyse them to support data-driven institutional decision-making.

## 3. Project Objectives

- Analyse student admission trends.
- Evaluate academic performance.
- Analyse attendance patterns.
- Examine student placement outcomes.
- Analyse fee collection and revenue trends.
- Develop meaningful data visualisations.
- Identify patterns and factors influencing student outcomes.

## 4. Project Scope

The project covers the following analytical areas:

1. Student Admission Analysis
2. Academic Performance Analysis
3. Attendance Analysis
4. Placement Analysis
5. Fees and Revenue Analysis
6. Integrated Final Analysis

## 5. Technology Stack

- Python 3.11
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Plotly
- Scikit-learn
- Jupyter Notebook
- SQLAlchemy
- PostgreSQL
- Git and GitHub
- Pytest

## 6. Project Folder Structure

```text
Student_Admission_Performance_Placement_Analytics/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── notebooks/
│   ├── 01_data_collection.ipynb
│   ├── 02_data_cleaning.ipynb
│   ├── 03_admission_analysis.ipynb
│   ├── 04_performance_analysis.ipynb
│   ├── 05_attendance_analysis.ipynb
│   ├── 06_placement_analysis.ipynb
│   ├── 07_fees_analysis.ipynb
│   └── 08_final_analysis.ipynb
│
├── src/
│   ├── __init__.py
│   ├── data_collection/
│   ├── data_cleaning/
│   ├── admission_analysis/
│   ├── performance_analysis/
│   ├── attendance_analysis/
│   ├── placement_analysis/
│   └── fees_analysis/
│
├── visualizations/
│   ├── admission_charts/
│   ├── performance_charts/
│   ├── attendance_charts/
│   ├── placement_charts/
│   └── revenue_charts/
│
├── reports/
├── dashboard/
├── tests/
│
├── main.py
├── requirements.txt
├── README.md
└── .gitignore
```

## 7. Installation Instructions

### Step 1: Clone the repository

```bash
git clone <repository-url>
```

### Step 2: Navigate to the project directory

```bash
cd Student_Admission_Performance_Placement_Analytics
```

### Step 3: Create virtual environment

```bash
python -m venv venv
```

### Step 4: Activate virtual environment

Windows:

```bash
venv\Scripts\activate
```

### Step 5: Install dependencies

```bash
pip install -r requirements.txt
```

## 8. Execution Instructions

Run the main Python file:

```bash
python main.py
```

Run unit tests:

```bash
pytest -v
```

Launch Jupyter Notebook:

```bash
jupyter notebook
```

## 9. Team Contributions

The project follows a collaborative Git and GitHub workflow.

- Team Lead: Repository management, project structure and coordination.
- Team Members: Development, data collection, preprocessing, analysis and visualisation.
- All contributors: Code review, documentation and testing.

## 10. Project Status

**Current Phase:** Project Setup & Folder Structure

**Sprint:** Sprint 1

**Task:** SAPA-01

The initial development environment and repository structure are being configured in preparation for data collection and analysis.