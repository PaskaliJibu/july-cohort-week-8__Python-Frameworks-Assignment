# CORD-19 Data Explorer (Frameworks Assignment)

## 📌 Overview
This project analyzes the **CORD-19 metadata.csv** dataset and builds a simple **Streamlit web application** to explore COVID-19 research papers.  
The project demonstrates basic data science workflow:
- Loading and exploring real-world data
- Cleaning and preparing datasets
- Creating visualizations
- Building an interactive Streamlit app

---

## 📊 Dataset
We use the **metadata.csv** file from the [CORD-19 dataset](https://www.kaggle.com/allen-institute-for-ai/CORD-19-research-challenge).  
It contains:
- Paper titles and abstracts
- Publication dates
- Authors and journals
- Source information

---

## ⚙️ Setup Instructions
Clone the repo and install dependencies:
```bash
git clone https://github.com/<your-username>/Frameworks_Assignment.git
cd Frameworks_Assignment
pip install -r requirements.txt
```

Download the dataset and place `metadata.csv` in the repo root.

---

## 🚀 Usage
### Run Analysis Notebook
Open:
```bash
jupyter notebook notebooks/analysis.ipynb
```

### Run Streamlit App
```bash
streamlit run app.py
```

---

## 📈 Features
- Publications count over years
- Top publishing journals
- Word frequency and word cloud for paper titles
- Interactive year filter
- Table preview of research papers

---

## 📝 Reflection
### Challenges
- Handling missing values (many rows lacked publication dates or abstracts).
- Dataset size required filtering down for faster exploration.

### Learnings
- Practiced data cleaning with Pandas.
- Learned to visualize trends with Matplotlib/Seaborn.
- Gained hands-on experience with Streamlit interactivity.

---

## ✅ Deliverables
- **Notebook (`analysis.ipynb`)** → data cleaning, EDA, and visualizations  
- **Streamlit app (`app.py`)** → interactive exploration  
- **Documentation (`README.md`)** → overview, setup, findings, reflection  
