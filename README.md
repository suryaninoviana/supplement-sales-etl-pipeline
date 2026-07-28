# Supplement Sales ETL Pipeline

### Python | PySpark | Apache Airflow | Great Expectations | MongoDB Atlas

An end-to-end Data Engineering project that automates an ETL (Extract, Transform, Load) pipeline for supplement sales data. The pipeline extracts raw sales data using PySpark, performs data cleaning and validation with Great Expectations, and loads the processed dataset into MongoDB Atlas. Apache Airflow orchestrates the workflow through automated scheduling.

---

# 📌 Project Overview

This project demonstrates the implementation of an automated ETL pipeline for processing supplement sales data obtained from a public Kaggle dataset.

The pipeline extracts raw CSV data using PySpark, performs data cleaning and preprocessing based on exploratory data analysis, validates data quality using Great Expectations, and loads the validated dataset into MongoDB Atlas.

Apache Airflow is used to orchestrate and automate the ETL workflow through scheduled execution, ensuring that data processing can run consistently without manual intervention.

---

# 🎯 Business Problem

Retail companies rely on accurate sales data to monitor product performance, analyze customer purchasing behavior, and support business decision-making.

However, raw sales datasets often contain duplicate records, missing values, inconsistent formatting, and invalid data types that reduce data quality and may lead to inaccurate analytical results.

This project addresses these challenges by building an automated ETL pipeline that cleans, validates, and stores high-quality supplement sales data in MongoDB Atlas, making the dataset ready for downstream analytics and reporting.

---

# 🏗 Pipeline Architecture

```text
        Supplement Sales Dataset (CSV)
                    │
                    ▼
           Extract (PySpark)
                    │
                    ▼
      Data Cleaning & Transformation
                    │
                    ▼
Data Validation (Great Expectations)
                    │
                    ▼
         Load to MongoDB Atlas
                    │
                    ▼
          Analytics-Ready Dataset
```

---

# ⚙️ Workflow

The ETL pipeline consists of three main stages:

1. **Extract**
   - Read raw supplement sales data using PySpark.

2. **Transform**
   - Clean duplicate records.
   - Handle missing values.
   - Standardize column names.
   - Convert data types.
   - Prepare the dataset for analysis.

3. **Load**
   - Validate data quality using Great Expectations.
   - Load the validated dataset into MongoDB Atlas.

Apache Airflow automates these stages by executing them according to a predefined schedule.

---

# 📊 Data Processing

The transformation process includes:

- Removing duplicate records
- Handling missing values
- Standardizing column names
- Converting numeric data types
- Formatting date columns
- Removing unnecessary whitespace
- Preparing the dataset for MongoDB storage

---

# ✅ Data Validation

Data quality validation was performed using **Great Expectations**.

The validation rules include:

- Transaction ID must be unique
- Quantity must be within the expected range
- Product Category must belong to predefined categories
- Required columns must not contain null values
- Sales Amount must have the correct numeric data type
- Product Name must have an appropriate character length
- Date values must follow the expected format

All validation rules successfully passed before loading the data into MongoDB Atlas.

---

# 🗄 MongoDB Storage

The cleaned and validated dataset is stored in **MongoDB Atlas**, a cloud-based NoSQL database.

MongoDB stores data as flexible JSON-like documents, making it suitable for semi-structured datasets and scalable data engineering workflows.

---

# ⏰ Workflow Scheduling

Apache Airflow orchestrates the ETL pipeline with the following workflow:

```
Extract
     ↓
Transform
     ↓
Load
```

Schedule:

- Every Saturday
- 09:10 AM
- 09:20 AM
- 09:30 AM

---

# 🛠 Tech Stack

| Category | Technology |
|----------|------------|
| Programming Language | Python |
| Data Processing | PySpark |
| Workflow Orchestration | Apache Airflow |
| Data Validation | Great Expectations |
| Database | MongoDB Atlas |
| Database Connector | PyMongo |
| Data Exploration | Pandas |
| Version Control | Git & GitHub |

---

# 📂 Project Structure

```text
supplement-sales-etl-pipeline/

├── dags/
│   └── supplement_sales_etl_dag.py
│
├── scripts/
│   ├── extract.py
│   ├── transform.py
│   └── load.py
│
├── notebooks/
│   └── data_exploration_validation.ipynb
│
├── data/
│   └── supplement_sales_raw.csv
│
├── screenshots/
│   ├── airflow_dag_graph.png
│   └── mongodb_collection.png
│
├── README.md
├── requirements.txt
├── .gitignore
└── LICENSE
```

---

# 📸 Project Screenshots

## Airflow DAG

> Add your Airflow DAG Graph screenshot here.

```markdown
![Airflow DAG](screenshots/airflow_dag_graph.png)
```

## MongoDB Atlas

> Add your MongoDB Atlas screenshot here.

```markdown
![MongoDB Atlas](screenshots/mongodb_collection.png)
```

---

# ✨ Features

- Automated ETL Pipeline
- Apache Airflow DAG
- PySpark Data Processing
- Data Cleaning & Transformation
- Great Expectations Validation
- MongoDB Atlas Integration
- Automated Workflow Scheduling

---

# 💡 Skills Demonstrated

- ETL Pipeline Development
- Apache Airflow
- PySpark
- Data Cleaning
- Data Validation
- Great Expectations
- MongoDB Atlas
- PyMongo
- Workflow Automation
- Data Engineering Best Practices

---

# 🚀 How to Run

## 1. Clone this repository

```bash
git clone https://github.com/YOUR_USERNAME/supplement-sales-etl-pipeline.git
```

## 2. Move into the project directory

```bash
cd supplement-sales-etl-pipeline
```

## 3. Install the required libraries

```bash
pip install -r requirements.txt
```

## 4. Configure MongoDB Atlas

Update your MongoDB connection string inside the `load.py` file.

## 5. Start Apache Airflow

```bash
airflow standalone
```

## 6. Run the DAG

Open the Airflow UI and trigger the DAG to execute the ETL pipeline.

---

# 👩‍💻 My Contributions

Throughout this project, I was responsible for:

- Designing the ETL pipeline architecture.
- Developing PySpark scripts for data extraction and transformation.
- Performing data cleaning and preprocessing.
- Implementing data validation using Great Expectations.
- Loading validated data into MongoDB Atlas.
- Building an automated Apache Airflow DAG.
- Documenting the project and workflow.

---

# 🌱 Future Improvements

Potential future enhancements include:

- Docker containerization
- Cloud deployment (AWS/GCP)
- CI/CD pipeline integration
- Email notifications for pipeline failures
- Logging and monitoring
- Incremental data loading
- Integration with a cloud data warehouse

---

# 📄 License

This project was developed for educational and portfolio purposes as part of the **Hacktiv8 Comprehensive Data Analytics Program**.

---

# 👤 Author

**Suryani Noviana**

**LinkedIn**
https://www.linkedin.com/in/suryani-noviana

**GitHub**
https://github.com/suryaninoviana
