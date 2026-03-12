# 🧠 AI Fake News Detection System

An AI-powered web application that detects whether a news article is **Real or Fake** using **Natural Language Processing (NLP)** and **Machine Learning**.

The system analyzes the text of a news article and predicts its authenticity with a confidence score.

---

## 🚀 Features

- Detects **Fake vs Real News**
- Uses **Natural Language Processing (TF-IDF)**
- Trained with multiple Machine Learning models
- Interactive **Streamlit Web Application**
- Displays **prediction confidence**

---

## 🛠 Technologies Used

- Python
- Scikit-learn
- Pandas
- NumPy
- Streamlit
- Natural Language Processing (TF-IDF)

---

## 🤖 Machine Learning Models

The following models were trained and evaluated:

- Logistic Regression
- Multinomial Naive Bayes
- Random Forest

## Dataset

The dataset used for training the model can be downloaded from:

https://www.kaggle.com/datasets/clmentbisaillon/fake-and-real-news-dataset

After comparing performance, **Logistic Regression achieved the highest accuracy and was used in the final deployed model.**

---

## 📊 Model Accuracy

Logistic Regression achieved an accuracy of approximately **98%** on the test dataset.

---

## 📂 Project Structure
fake-news-detector
│
├── app
│   └── app.py
│
├── dataset
│   ├── Fake.csv
│   └── True.csv
│
├── model
│   ├── model.pkl
│   └── vectorizer.pkl
│
├── notebook
│   └── fake_news_model.ipynb
│
├── screenshots
│   ├── app_interface.png
│   ├── fake_prediction.png
│   └── real_prediction.png
│
└── README.md


---

## 🖥 Application Screenshots

### Application Interface

![App Interface](screenshots/app_interface.png)

### Fake News Prediction

![Fake News Detection](screenshots/fake_prediction.png)

### Real News Prediction

![Real News Detection](screenshots/real_prediction.png)

---

## ⚙️ How to Run the Project

1. Clone the repository
git clone https://github.com/your-username/fake-news-detector.git

2. Install dependencies
pip install -r requirements.txt

3. Run the Streamlit application
streamlit run app/app.py


---

## 📌 Future Improvements

- Use **Deep Learning models (LSTM / BERT)**
- Add **live news API verification**
- Improve model accuracy with larger datasets
- Deploy the application online

---

## 👩‍💻 Author

AI/ML Project built to demonstrate **Machine Learning and NLP skills for real-world applications.**
