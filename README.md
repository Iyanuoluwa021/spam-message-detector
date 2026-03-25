# 🚀 Spam Message Detector Web App

[![Python](https://img.shields.io/badge/Python-3.11-blue)](https://www.python.org/)
[![Flask](https://img.shields.io/badge/Flask-2.3-brightgreen)](https://flask.palletsprojects.com/)
[![Scikit-learn](https://img.shields.io/badge/Scikit--learn-1.3-yellowgreen)](https://scikit-learn.org/)
[![License](https://img.shields.io/badge/License-MIT-lightgrey)](LICENSE)

A **modern, interactive Spam Message Detector** built with **Python, Flask, TF-IDF, and Logistic Regression**.  
Check messages in real-time and see if they are **spam** or **safe** with confidence scores.  

---

## 🌐 Live Demo

> [Click here to try the live app](#) *(replace `#` with your deployed URL)*

---

## 💡 Features

- ✅ Detect spam messages in real-time  
- 🖤 Dark/Light Mode toggle  
- 📜 History of last 5 messages checked  
- 🎨 Professional UI with Bootstrap and Font Awesome  
- 💯 Confidence score for each prediction  
- 📱 Fully responsive (mobile & desktop)  
- ⚡ Animated feedback when checking messages  

---

## 🎬 Demo GIFs

**Dark Mode Example**  
![Dark Mode](./demo_dark.gif)  

**Light Mode Example**  
![Light Mode](./demo_light.gif)  

---

## 🛠️ Tech Stack

- **Python 3**  
- **Flask** – Web framework  
- **Scikit-learn** – ML model  
- **Pandas** – Data processing  
- **Bootstrap 5** – Frontend styling  
- **Font Awesome** – Icons  
- **Joblib** – Save/load model  

---

## 📁 Project Structure

```text
spam-web-app/
├── app.py                  # Flask backend
├── model.py                # ML training script
├── spam.csv                # Dataset
├── spam_model.pkl          # Saved trained model
├── tfidf_vectorizer.pkl    # Saved TF-IDF vectorizer
├── templates/
│   └── index.html          # Web interface
└── static/
    ├── style.css           # Custom styles
    └── script.js           # JS for dark mode & animations
⚡ Quick Start
1️⃣ Install Dependencies
pip install pandas scikit-learn flask
2️⃣ Train the Model
python model.py

Generates:

spam_model.pkl
tfidf_vectorizer.pkl
3️⃣ Run the Web App
python app.py

Open in browser:

http://127.0.0.1:5000
📝 How to Use
Type a message in the input box
Click Check Message
See spam/safe prediction with confidence score
Last 5 checked messages appear below
Toggle Dark/Light Mode using the button
📊 Dataset

Uses the SMS Spam Collection Dataset:
UCI SMS Spam Collection Dataset

Ensure spam.csv is in the root folder. Messages with commas must be wrapped in quotes " ".

🌟 Optional Enhancements
Copy-to-clipboard button for results
Fade-in/out animations for history
Extended message history
User login to save personal messages
⚖️ License

MIT License – feel free to use, modify, and deploy.

🚀 Portfolio Ready

This project demonstrates:

Text ML with Logistic Regression
Flask web development
Modern responsive UI with Bootstrap
Full deployment workflow

Perfect for showcasing on GitHub or your portfolio website.


---

✅ **Next Steps for Maximum Impact:**

1. Record **screen capture GIFs** for dark & light mode (`demo_dark.gif` / `demo_light.gif`)  
2. Add **live demo link** to Heroku, Railway, or Vercel  
3. Add a **nice screenshot** of the app in README header for instant visual impact