# 🚀 Fog Recommender System

An intelligent product recommendation system deployed in a **Fog Computing** environment using **Content-Based Filtering**, **TF-IDF Vectorization**, and the **K-Nearest Neighbors (KNN)** algorithm.

The system provides fast and accurate product recommendations by processing user preferences locally at the Fog layer, reducing latency while improving the recommendation experience.

> 🎓 Graduation Project  
> 📖 License: MIT License

---

# 💡 Overview

This project combines **Artificial Intelligence**, **Machine Learning**, and **Fog Computing** to build a modern recommendation system.

Instead of relying solely on cloud computing, the recommendation model is deployed in a Fog Computing environment to reduce response time and improve scalability.

The recommendation engine analyzes user preferences such as:

- Product Category
- Brand
- Product Features

and recommends the most relevant products from the **Amazon Products Dataset**.

---

# 📥 Download Trained Model

The trained recommendation model is **not included** in this repository due to GitHub file size limitations.

Before running the project, download the trained model from the following Google Drive link:

🔗 **Google Drive:**

https://drive.google.com/file/d/1eBp4Vn8hsQ93HB3gLyuJr4-ysa2Q147Y/view?usp=sharing
---

## Model Setup

### 1️⃣ Download the trained model

Download the file:

```text
model_recommendations.pkl
```

from the Google Drive link above.

### 2️⃣ Create the following folder (if it does not already exist)

```text
model/
```

### 3️⃣ Place the downloaded file inside the folder

```text
fog-recommender-system/
│
├── model/
│   └── model_recommendations.pkl
```

The final path should be:

```text
fog-recommender-system/model/model_recommendations.pkl
```
---

> **Important:** The application will not start unless the trained model is placed inside the `model/` directory.

# 🏗️ System Architecture

![Architecture](docs/Architecture.png)

---

# ⚙️ System Workflow

![System Workflow](docs/workflow.png)

---

# 🌐 Web Application

The web application allows users to obtain personalized product recommendations through an intuitive interface.

![Home](screenshots/Home.png)

![Recommendation](screenshots/Recommendation.png)

![Ratings](screenshots/Ratings.png)

## Features

- Product Category Search
- Brand Filtering
- Product Feature Search
- Dynamic Recommendation Results
- Product Images
- Similarity Score
- Performance Timing
- Responsive Design

---

# 🧠 Recommendation Pipeline

1. User enters product preferences.
2. Query is converted into numerical vectors using **TF-IDF**.
3. The trained **KNN model** finds the nearest products.
4. Products are ranked according to:
   - Product Rating
   - Similarity Distance
5. The Top-N recommendations are displayed.

---

# 🤖 Machine Learning Model

- **Recommendation Technique:** Content-Based Filtering
- **Feature Extraction:** TF-IDF Vectorizer
- **Similarity Algorithm:** K-Nearest Neighbors (KNN)
- **Model Serialization:** Joblib (.pkl)

---

# 📊 Model Evaluation

The recommendation model was evaluated using **Mean Absolute Error (MAE)** and **Root Mean Squared Error (RMSE)** for different values of **K**.

| Metric | Description |
|---------|-------------|
| **MAE** | Measures the average absolute difference between predicted ratings and actual ratings. |
| **RMSE** | Penalizes larger prediction errors and evaluates overall prediction quality. |

## Mean Absolute Error (MAE)

![MAE Curve](docs/mae_curve.png)

## Root Mean Squared Error (RMSE)

![RMSE Curve](docs/rmse_curve.png)

The MAE and RMSE curves illustrate the variation of prediction error as the number of neighbors (**K**) changes.

---

# 📊 Experimental Results

The proposed recommendation system was experimentally evaluated in both **Cloud Computing** and **Fog Computing** environments.

| Environment | Average Latency |
|-------------|----------------:|
| ☁️ Cloud Computing (Google Colab / GCP) | **1317 ms** |
| 🌫️ Fog Computing (Local Server) | **1075 ms** |

### Performance Improvement

- ⚡ Latency Reduction: **242 ms**
- 📈 Performance Improvement: **18.37% faster than Cloud**
- 🚀 Faster response through Fog deployment.
- 🌐 Reduced communication delay.

---

# 📦 Dataset

The recommendation system uses the **Amazon Products Dataset**, including product names, categories, brands, descriptions, features, ratings, prices, and images.

---

# 🛠️ Technologies Used

- Python
- Flask
- Scikit-learn
- Pandas
- NumPy
- Joblib
- HTML5
- CSS3
- JavaScript
- Bootstrap
- Tailwind CSS

---

# 📁 Project Structure

```text
fog-recommender-system/
│
├── app.py
├── README.md
├── requirements.txt
├── LICENSE
├── .gitignore
├── model/
│   └── model_recommendations.pkl
├── static/
├── templates/
│   └── index.html
├── docs/
│   ├── Architecture.png
│   ├── workflow.png
│   ├── mae_curve.png
│   └── rmse_curve.png
└── screenshots/
    ├── home.png
    ├── recommendation.png
    └── ratings.png
```

---

# ▶️ Installation

```bash
git clone https://github.com/HoussemBouagal/fog-recommender-system.git
cd fog-recommender-system
pip install -r requirements.txt
python app.py
```

Open: `http://127.0.0.1:5000`

---

# ⚡ Key Features

- AI-Based Recommendation System
- Content-Based Filtering
- TF-IDF Feature Extraction
- KNN
- Fog Computing Deployment
- Dynamic Product Recommendation
- Responsive Interface

---

# 📈 Future Improvements

- Collaborative Filtering
- Hybrid Recommendation System
- Deep Learning Models
- User Authentication
- Cloud–Fog Hybrid Architecture
- Explainable AI

---

# ⚠️ Disclaimer

This project was developed for **academic and research purposes** as a graduation project.

The Amazon Products Dataset is used exclusively for educational and research purposes.

---

# 👨‍💻 Author

**Houssem Eddine Bouagal**

- 📧 mouhamedhoussem813@gmail.com
- 🔗 LinkedIn: https://www.linkedin.com/in/houssem-eddine-bouagal-98025a297
- 🌐 Portfolio: https://houssembouagal.github.io/Portfolio/
- 💻 GitHub: https://github.com/HoussemBouagal

---

# ⭐ Support

If you found this project useful, consider giving it a **Star ⭐** on GitHub.
