# 🎓 Student Admission, Performance & Placement Analytics

An end-to-end data analytics project that follows the student lifecycle, from **admission** through **academic performance**, **attendance**, and **fee payments** to **placement**. It finds trends, flags at-risk students, and turns the results into insights the institution can act on.

---

## 📌 Table of Contents
- [Overview](#-overview)
- [Objectives](#-objectives)
- [Project Structure](#-project-structure)
- [Datasets](#-datasets)
- [Tech Stack](#-tech-stack)
- [Installation](#-installation)
- [Usage](#-usage)
- [Analysis Modules](#-analysis-modules)
- [Dashboard](#-dashboard)
- [Reports](#-reports)
- [Testing](#-testing)
- [Key Insights](#-key-insights)
- [Future Enhancements](#-future-enhancements)
- [Contributing](#-contributing)
- [License](#-license)
- [Author](#-author)

---

## 📖 Overview
Educational institutions produce data across many departments: admissions, academics, accounts, and the placement cell. This project brings those sources together into one dataset and analyses it to answer questions like:

- Which admission channels bring in the best-performing students?
- How does attendance affect academic results?
- What factors drive placement success?
- What do fee collection and revenue trends look like over time?

---

## 🎯 Objectives
- Combine several raw data sources into one clean dataset
- Analyse admission trends by course, year, and category
- Measure academic performance and find students who need support
- Study attendance patterns and how they relate to grades
- Assess placement rates, salary packages, and recruiter trends
- Track fee collection, pending dues, and revenue
- Present the findings through charts, PDF reports, and an interactive dashboard

---

## 📁 Project Structure
```
Student_Admission_Performance_Placement_Analytics/
│
├── README.md                    # Project documentation
├── requirements.txt             # Python dependencies
├── main.py                      # Runs the full pipeline
│
├── data/
│   ├── raw/                     # Original source data
│   │   ├── students.csv
│   │   ├── admissions.csv
│   │   ├── attendance.csv
│   │   ├── performance.csv
│   │   ├── placement.csv
│   │   └── fees.csv
│   └── processed/
│       └── final_student_dataset.csv   # Cleaned & merged dataset
│
├── notebooks/                   # Step-by-step exploratory analysis
│   ├── 01_data_collection.ipynb
│   ├── 02_data_cleaning.ipynb
│   ├── 03_admission_analysis.ipynb
│   ├── 04_performance_analysis.ipynb
│   ├── 05_attendance_analysis.ipynb
│   ├── 06_placement_analysis.ipynb
│   ├── 07_fees_analysis.ipynb
│   └── 08_final_analysis.ipynb
│
├── src/                         # Reusable source code
│   ├── __init__.py
│   ├── data_collection/load_data.py
│   ├── data_cleaning/clean_data.py
│   ├── admission_analysis/admission.py
│   ├── performance_analysis/performance.py
│   ├── attendance_analysis/attendance.py
│   ├── placement_analysis/placement.py
│   └── fees_analysis/fees.py
│
├── visualizations/              # Saved charts
│   ├── admission_charts/
│   ├── performance_charts/
│   ├── attendance_charts/
│   ├── placement_charts/
│   └── revenue_charts/
│
├── reports/                     # Generated PDF reports
│   ├── admission_report.pdf
│   ├── performance_report.pdf
│   ├── attendance_report.pdf
│   ├── placement_report.pdf
│   └── final_project_report.pdf
│
├── dashboard/
│   └── app.py                   # Interactive dashboard
│
└── tests/
    └── test_data_cleaning.py    # Unit tests
```

---

## 🗂 Datasets

| File | Description |
|------|-------------|
| `students.csv` | Student demographics: ID, name, gender, date of birth, city, category |
| `admissions.csv` | Admission details: course, admission year, entrance score, admission mode |
| `attendance.csv` | Attendance records per student, subject, and semester |
| `performance.csv` | Marks, grades, CGPA, and backlogs per semester |
| `placement.csv` | Placement status, company, role, and salary package |
| `fees.csv` | Fee amount, paid amount, pending dues, and payment dates |
| `final_student_dataset.csv` | Cleaned and merged dataset used for all analysis |

> All tables are joined on a common `student_id` key.

---

## 🛠 Tech Stack
- **Language:** Python 3.x
- **Data Processing:** Pandas, NumPy
- **Visualization:** Matplotlib, Seaborn, Plotly
- **Dashboard:** Streamlit
- **Notebooks:** Jupyter
- **Testing:** Pytest

---

## ⚙️ Installation

**1. Clone the repository**
```bash
git clone https://github.com/<your-username>/Student_Admission_Performance_Placement_Analytics.git
cd Student_Admission_Performance_Placement_Analytics
```

**2. Create and activate a virtual environment**
```bash
python -m venv venv

# Windows
venv\Scripts\activate

# macOS / Linux
source venv/bin/activate
```

**3. Install dependencies**
```bash
pip install -r requirements.txt
```

---

## 🚀 Usage

**Run the complete pipeline** (load → clean → analyse → save charts):
```bash
python main.py
```

**Explore the notebooks step by step:**
```bash
jupyter notebook notebooks/
```
Run the notebooks in numbered order, from `01` to `08`.

**Launch the dashboard:**
```bash
streamlit run dashboard/app.py
```

---

## 🔍 Analysis Modules

| Module | What it covers |
|--------|----------------|
| **Data Collection** | Loads all raw CSV files into DataFrames |
| **Data Cleaning** | Handles missing values, duplicates, data types, and outliers, then merges the datasets |
| **Admission Analysis** | Year-wise intake, course popularity, gender and category split, entrance score distribution |
| **Performance Analysis** | CGPA trends, subject-wise results, top performers, students with backlogs |
| **Attendance Analysis** | Attendance distribution, low-attendance alerts, attendance vs. performance correlation |
| **Placement Analysis** | Placement rate, salary packages (average, median, highest), top recruiters, CGPA vs. placement |
| **Fees Analysis** | Fee collection trends, pending dues, defaulters, revenue by course and year |

---

## 📊 Dashboard
The Streamlit dashboard offers:
- KPI cards: total students, average CGPA, placement %, revenue collected
- Filters by course, batch year, gender, and category
- Interactive charts for each analysis module
- Tables of at-risk students (low attendance, low CGPA, pending fees)

---

## 📑 Reports
PDF reports are saved in the `reports/` folder:
- `admission_report.pdf`: admission trends and demographics
- `performance_report.pdf`: academic performance summary
- `attendance_report.pdf`: attendance patterns and alerts
- `placement_report.pdf`: placement outcomes and recruiter insights
- `final_project_report.pdf`: combined findings and recommendations

---

## 🧪 Testing
Run the unit tests with:
```bash
pytest tests/
```

---

## 💡 Key Insights
> Replace these with your actual findings once the analysis is complete.

- Students with **attendance above 75%** score noticeably higher CGPAs
- **CGPA** is one of the strongest predictors of placement
- The **<course name>** programme has the highest placement rate
- About **<X>%** of students have pending fee dues, mostly in **<batch/course>**

---

## 🔮 Future Enhancements
- Machine learning models to predict placement and dropout risk
- Connect to a live database (MySQL / PostgreSQL) instead of CSV files
- Automate scheduled report generation
- Deploy the dashboard to Streamlit Cloud, Render, or Heroku
- Add login-based access for administrators and faculty

---

## 🤝 Contributing
Contributions are welcome.
1. Fork the repository
2. Create a feature branch (`git checkout -b feature/your-feature`)
3. Commit your changes (`git commit -m "Add your feature"`)
4. Push to the branch (`git push origin feature/your-feature`)
5. Open a Pull Request

---

## 📄 License
This project is licensed under the **MIT License**. See the `LICENSE` file for details.

---

## 👤 Author
**<Your Name>**
- GitHub: [@<your-username>](https://github.com/<your-username>)
- LinkedIn: [<your-profile>](https://linkedin.com/in/<your-profile>)
- Email: <your-email@example.com>

---
⭐ If you found this project helpful, consider giving it a star!