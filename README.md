# 🚀 AWS EMR Data Pipeline Project

## 📌 Project Overview

This project demonstrates an end-to-end data pipeline using AWS services where raw data is processed using Apache Spark on Amazon EMR and stored back in Amazon S3 in optimized Parquet format.

---

## 🏗️ Architecture

S3 (Raw Data) → EMR (Spark Processing) → S3 (Processed Data)

---

## 🧰 Technologies Used

* Amazon S3 (Storage)
* Amazon EMR (Cluster - EC2 based)
* Apache Spark (PySpark)
* Python
* Git & GitHub

---

## 📂 Dataset

A sample sales dataset (`sales_data.csv`) is used for processing.

---

## ⚙️ Workflow

1. Upload raw CSV data to S3
2. Create EMR cluster
3. Submit Spark job using PySpark script
4. Perform data transformations:

   * Remove null values
   * Create new derived column
5. Store output in Parquet format in S3

---

## 🧪 Spark Script (process_data.py)

* Reads CSV data from S3
* Applies transformation logic
* Writes processed data back to S3

---

## 📊 Output

Processed data is stored in S3:

```text
s3://payal-de-project/processed/sales/
```

Format:

* Parquet (optimized for analytics)

---

## 🧠 Key Learnings

* Setting up EMR cluster
* Running Spark jobs on AWS
* Debugging Spark failures using logs (stderr)
* Understanding lazy execution in Spark
* Handling S3 integration with EMR

---

## 🚀 How to Run

1. Upload dataset to S3
2. Create EMR cluster with Spark
3. Upload `process_data.py` to S3
4. Add Spark step in EMR
5. Run job and verify output in S3

---

## ⚠️ Important Notes (Real Experience)

* Ensure correct S3 file path (wrong path causes job failure or infinite running)
* Spark uses lazy execution → always use actions like `df.show()` to trigger execution
* Small EMR instance configurations may lead to slow or stuck jobs
* Always check logs (`stderr`) for debugging failures
* Keep cluster configuration balanced (not too small, not too large)
* Ensure IAM roles have proper S3 access permissions
* Always terminate EMR cluster after job completion

---

## 📌 Future Improvements

* AWS Glue integration for ETL automation
* Athena for querying processed data
* Incremental data pipeline implementation
* Scheduling using Airflow

---

## 👩‍💻 Author

Payal Gawande

---

💡 Note: All AWS resources were deleted after project completion to avoid unnecessary costs.
