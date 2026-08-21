# PhishSense – AI-Powered Phishing Email Detection System

PhishSense is a machine learning-based phishing email detection system that classifies email content as **phishing** or **legitimate** using Natural Language Processing and supervised machine learning.

The system uses **TF-IDF feature extraction** to convert email text into numerical features and evaluates multiple machine learning classifiers. The best-performing **Random Forest** model is deployed through a Streamlit web application for real-time email analysis.

## Features

* Phishing vs. legitimate email classification
* TF-IDF-based text feature extraction
* Comparison of multiple machine learning classifiers
* Random Forest-based final prediction model
* Prediction confidence score
* Email risk classification
* Suspicious keyword detection
* Interactive Streamlit web interface

## Machine Learning Models

The following models were evaluated:

* Logistic Regression
* Naïve Bayes
* Linear SVM
* Random Forest

## Results

| Model               |   Accuracy |  Precision |     Recall |   F1-Score |
| ------------------- | ---------: | ---------: | ---------: | ---------: |
| Logistic Regression |     97.95% |     97.71% |     98.39% |     98.05% |
| Naïve Bayes         |     96.15% |     97.70% |     94.85% |     96.26% |
| Linear SVM          |     98.53% |     98.45% |     98.74% |     98.60% |
| **Random Forest**   | **98.65%** | **98.80%** | **98.62%** | **98.71%** |

The Random Forest classifier achieved the best overall performance and was selected for deployment.

The Random Forest ROC curve achieved an **AUC of 0.9988**.

## Technology Stack

* Python
* Pandas
* NumPy
* Scikit-learn
* TF-IDF
* Random Forest
* Joblib
* Streamlit
* Jupyter Notebook

## Project Structure

```text
PhishSense/
│
├── app/
│   └── app.py
│
├── models/
│   ├── random_forest_model.pkl
│   └── tfidf_vectorizer.pkl
│
├── notebooks/
│   └── PhishSense.ipynb
│
├── README.md
├── requirements.txt
├── .gitignore
└── LICENSE
```

## How to Run Locally

### 1. Clone the repository

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
cd PhishSense
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Run the Streamlit application

```bash
streamlit run app/app.py
```

The application will open in your browser at the local Streamlit address.

## How It Works

```text
Email Text
    ↓
Text Preprocessing
    ↓
TF-IDF Feature Extraction
    ↓
Random Forest Classifier
    ↓
Prediction
    ↓
Confidence + Risk Level + Suspicious Keywords
```

## Future Improvements

* URL and email-header analysis
* Attachment analysis
* Deep learning-based classification
* Explainable AI techniques
* Continuous retraining using newer phishing datasets
* Browser or email-client integration

## Author

**Sanya Arora**

B.Tech – Electronics and Communication Engineering
Manipal Institute of Technology, Manipal
