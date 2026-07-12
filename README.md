# 🚀 Fog Recommender System

An intelligent product recommendation system deployed in a **Fog Computing** environment using **Content-Based Filtering**, **TF-IDF Vectorization**, and the **K-Nearest Neighbors (KNN)** algorithm.

The system processes recommendation requests at the **Fog layer** to reduce response latency while maintaining high recommendation accuracy.

> 🎓 **Master's Graduation Project**  
> 📄 **Presented at the 8th International Conference I'AM 2025**  
> 📜 **License:** MIT License

---

# 📖 Overview

This project integrates **Artificial Intelligence**, **Machine Learning**, and **Fog Computing** to build a modern recommendation system.

Unlike traditional cloud-based recommendation systems, the recommendation engine is deployed at the **Fog layer**, allowing faster processing by bringing computation closer to users.

The system analyzes user preferences such as:

- Product Category
- Brand
- Product Features

and recommends the most relevant products from the **Amazon Products Dataset**.

---

# ✨ Key Features

- 🤖 AI-Based Product Recommendation
- 🌫️ Fog Computing Deployment
- 📚 Content-Based Filtering
- 🔎 TF-IDF Feature Extraction
- 🎯 K-Nearest Neighbors (KNN)
- ⚡ Low-Latency Recommendations
- 🖼️ Product Images
- ⭐ Similarity Score
- 📊 Performance Timing
- 📱 Responsive Web Interface

---

# 🏗️ System Architecture

<p align="center">
<img src="docs/Architecture.png" width="900">
</p>

---

# ⚙️ System Workflow

<p align="center">
<img src="docs/workflow.png" width="900">
</p>

---

# 🌐 Web Application

The application provides personalized product recommendations through an intuitive web interface.

## Home Page

<p align="center">
<img src="screenshots/Home.png" width="900">
</p>

## Recommendation Results

<p align="center">
<img src="screenshots/Recommendation.png" width="900">
</p>

## Product Ratings

<p align="center">
<img src="screenshots/Ratings.png" width="900">
</p>

---

# 🧠 Recommendation Pipeline

The recommendation process consists of the following steps:

1. User enters product preferences.
2. Input is transformed into numerical vectors using **TF-IDF**.
3. The trained **KNN** model retrieves the nearest products.
4. Products are ranked based on:
   - Product Rating
   - Similarity Distance
5. The Top-N recommendations are displayed.

---

# 🤖 Machine Learning Model

| Component | Technique |
|-----------|-----------|
| Recommendation Method | Content-Based Filtering |
| Feature Extraction | TF-IDF Vectorizer |
| Similarity Algorithm | K-Nearest Neighbors (KNN) |
| Model Serialization | Joblib (.pkl) |

---

# 📊 Experimental Results

The experimental evaluation compared deploying the recommendation engine on the **Cloud** versus the **Fog layer**.

| Environment | Average Latency |
|-------------|----------------:|
| ☁️ Cloud Computing (Google Colab / GCP) | **1317 ms** |
| 🌫️ Fog Computing (Local Server) | **1075 ms** |

### Performance Improvement

- ⚡ Latency Reduction: **242 ms**
- 📈 **18.37% faster** than Cloud deployment
- 🚀 Lower response time
- 🌐 Reduced communication delay

---

# 📈 Model Evaluation

The recommendation model was evaluated using standard regression metrics.

| Metric | Description |
|---------|-------------|
| **MAE** | Measures the average absolute prediction error |
| **RMSE** | Penalizes larger prediction errors |

## Mean Absolute Error (MAE)

<p align="center">
<img src="docs/mae_curve.png" width="700">
</p>

## Root Mean Squared Error (RMSE)

<p align="center">
<img src="docs/rmse_curve.png" width="700">
</p>

---

# 🏆 Research Contribution

This project was completed as part of the requirements for obtaining the **Master's Degree in Computer Science**.

The research focuses on designing and implementing an intelligent recommendation system deployed in a **Fog Computing** environment using **Machine Learning** techniques.

The experimental evaluation demonstrated that Fog Computing significantly reduces response latency while preserving recommendation quality.

---
# 🎓 Graduation Project

This repository contains my **Master's Graduation Project**, completed as part of the requirements for obtaining the **Master's Degree in Computer Science**.

The project focuses on the design and implementation of an intelligent product recommendation system deployed in a **Fog Computing** environment using **Machine Learning** techniques.

The proposed system leverages **Content-Based Filtering**, **TF-IDF Vectorization**, and the **K-Nearest Neighbors (KNN)** algorithm to deliver fast and accurate recommendations while reducing response latency by processing requests closer to end users.

The experimental evaluation demonstrated that deploying the recommendation engine at the **Fog layer** significantly reduced response latency compared with traditional **Cloud Computing**, while maintaining the same recommendation quality.

This work was successfully completed as my **Master's graduation project** and later presented at the **8th International Conference I'AM 2025** as part of my research in **Computer Science**.

---
# 🎤 Conference Presentation

The research was successfully presented at the **8th International Conference I'AM 2025**, organized by the **University of 8 May 1945 Guelma (Algeria)**.

## Conference Poster

<p align="center">
<img src="docs/article.png" width="900">
</p>

### Conference Information

- 📅 Conference: **8th International Conference I'AM 2025**
- 🏛️ Institution: University of 8 May 1945 Guelma
- 📍 Location: Guelma, Algeria
- 🎓 Research Type: Master's Graduation Research
- 📌 Presentation Format: Scientific Poster

### Research Contributions

- Designed a Fog-based recommendation architecture for IoT environments.
- Implemented a Content-Based Recommendation System using TF-IDF and KNN.
- Compared Cloud Computing and Fog Computing deployments.
- Achieved an **18.37% reduction in response latency** while maintaining recommendation accuracy.

---

# 📦 Dataset

The project uses the **Amazon Products Dataset**, including:

- Product Name
- Category
- Brand
- Description
- Features
- Rating
- Price
- Images

---

# 🛠️ Technologies Used

### Programming

- Python
- JavaScript
- HTML5
- CSS3

### Machine Learning

- Scikit-learn
- Pandas
- NumPy
- Joblib

### Web Framework

- Flask

### Front-End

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
│
├── model/
│   └── model_recommendations.pkl
│
├── static/
│
├── templates/
│   └── index.html
│
├── docs/
│   ├── Architecture.png
│   ├── workflow.png
│   ├── article.png
│   ├── mae_curve.png
│   └── rmse_curve.png
│
└── screenshots/
    ├── Home.png
    ├── Recommendation.png
    └── Ratings.png
```

---

# 📥 Download Trained Model

The trained model is **not included** in this repository because it exceeds GitHub's file size limit.

Download it from Google Drive:

📥 **Google Drive**

https://drive.google.com/file/d/1eBp4Vn8hsQ93HB3gLyuJr4-ysa2Q147Y/view?usp=sharing

### Installation

Create the following directory:

```text
model/
```

Place the downloaded file inside:

```text
fog-recommender-system/
└── model/
    └── model_recommendations.pkl
```

Final path:

```text
fog-recommender-system/model/model_recommendations.pkl
```

> **Important:** The application will not start unless the trained model is located inside the `model/` directory.

---

# ▶️ Installation

```bash
git clone https://github.com/HoussemBouagal/fog-recommender-system.git

cd fog-recommender-system

pip install -r requirements.txt

python app.py
```

Open your browser:

```
http://127.0.0.1:5000
```

---

# 🚀 Future Improvements

- Collaborative Filtering
- Hybrid Recommendation System
- Deep Learning-Based Recommendations
- User Authentication
- Cloud–Fog Hybrid Architecture
- Explainable AI (XAI)

---

# ⚠️ Disclaimer

This project was developed for **academic and research purposes** as part of a Master's graduation project.

---

# 👨‍💻 Author

**Houssem Eddine Bouagal**

📧 Email: mouhamedhoussem813@gmail.com

🔗 LinkedIn

https://www.linkedin.com/in/houssem-eddine-bouagal-98025a297

🌐 Portfolio

https://houssembouagal.github.io/Portfolio/

---

# ⭐ Support

If you found this project useful, consider giving it a **Star ⭐** on GitHub.

Your support helps improve and maintain the project.
