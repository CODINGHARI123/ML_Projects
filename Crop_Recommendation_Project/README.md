# 🌾 CropSense AI — Smart Crop Recommendation System

> An AI-powered, professionally designed multi-page web application for intelligent crop recommendation based on soil and climate parameters.

![Python](https://img.shields.io/badge/Python-3.8+-3776AB?style=flat-square&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-1.32+-FF4B4B?style=flat-square&logo=streamlit&logoColor=white)
![Scikit-learn](https://img.shields.io/badge/Scikit--learn-1.3+-F7931E?style=flat-square&logo=scikit-learn&logoColor=white)
![Plotly](https://img.shields.io/badge/Plotly-5.18+-3F4F75?style=flat-square&logo=plotly&logoColor=white)
![Accuracy](https://img.shields.io/badge/Model%20Accuracy-98.86%25-2E7D32?style=flat-square)

---

## 📌 Overview

**CropSense AI** is a professional crop recommendation system that uses machine learning to suggest the best crop based on soil nutrient levels and environmental conditions. It features an interactive multi-page Streamlit web interface with rich data visualizations, a crop knowledge base, and real-time AI predictions.

---

## ✨ Features

| Feature | Description |
|---|---|
| 🎯 **Smart Prediction** | AI-powered crop recommendation using Random Forest (98.86% accuracy) |
| 📊 **Interactive Analytics** | 10+ interactive Plotly charts — histograms, heatmaps, boxplots, scatter plots |
| 🌱 **Crop Knowledge Base** | Detailed profiles for all 22 crops with growing conditions, seasons & uses |
| 📡 **Radar Profile** | Visual radar chart showing your soil parameter profile |
| 🌡️ **Gauge Charts** | Temperature and pH gauge indicators for crop conditions |
| 📅 **Seasonal Calendar** | Visual crop calendar organized by Kharif, Rabi, Summer & more |
| 🏆 **Model Comparison** | Compare all 6 ML models with grouped bar and radar charts |
| 🔍 **Crop Search & Filter** | Search and filter crops by name or growing season |

---

## 🤖 Machine Learning Pipeline

### Input Features (7 Parameters)

| Parameter | Unit | Description |
|---|---|---|
| **N** | kg/ha | Nitrogen content in soil |
| **P** | kg/ha | Phosphorus content in soil |
| **K** | kg/ha | Potassium content in soil |
| **Temperature** | °C | Average ambient temperature |
| **Humidity** | % | Relative humidity |
| **pH** | scale | Soil pH level |
| **Rainfall** | mm | Average annual rainfall |

### Models Evaluated

| Model | Accuracy | F1 Score |
|---|---|---|
| **Random Forest ✅** | **98.86%** | **98.86%** |
| Decision Tree | 97.95% | 97.96% |
| SVM | 97.27% | 97.26% |
| KNN (k=23) | 97.27% | 97.26% |
| Voting Ensemble | 97.27% | 97.26% |
| Logistic Regression | 95.00% | 94.98% |

### Target Classes (22 Crops)

🌾 Rice · 🌽 Maize · 🫘 Chickpea · 🫘 Kidney Beans · 🫘 Pigeon Peas · 🫘 Moth Beans · 🌿 Mung Bean · 🫘 Black Gram · 🫘 Lentil · 🍎 Pomegranate · 🍌 Banana · 🥭 Mango · 🍇 Grapes · 🍉 Watermelon · 🍈 Muskmelon · 🍎 Apple · 🍊 Orange · 🍑 Papaya · 🥥 Coconut · 🌸 Cotton · 🌿 Jute · ☕ Coffee

---

## 🗂 Project Structure

```
Crop_Recommendation_Project/
│
├── app.py                        # 🏠 Home page (entry point)
│
├── pages/
│   ├── 1_Prediction.py           # 🌾 Crop prediction page
│   ├── 2_Analytics.py            # 📊 Data analytics & visualizations
│   └── 3_Crop_Guide.py           # 🌱 Crop knowledge base
│
├── utils/
│   ├── __init__.py
│   └── crop_data.py              # Crop info, parameter metadata, model results
│
├── Crop_dataset.csv              # Training dataset (2,200 records)
├── crop_prediction_model.pkl     # Trained Random Forest model
├── Crop_Recommendation.ipynb     # ML training notebook
├── requirements.txt              # Python dependencies
└── README.md                     # This file
```

---

## 🚀 Getting Started

### Prerequisites

- Python 3.8 or higher
- pip package manager

### Installation

**1. Clone or navigate to the project folder:**
```bash
cd Crop_Recommendation_Project
```

**2. Install dependencies:**
```bash
pip install -r requirements.txt
```

**3. Run the app:**
```bash
streamlit run app.py
```

**4. Open your browser at:** `http://localhost:8501`

---

## 📱 App Pages

### 🏠 Home Page (`app.py`)
- Hero banner with project overview
- Feature highlights and key statistics
- Model performance comparison chart
- Supported crop gallery (all 22 crops)
- Input parameters reference table

### 🌾 Prediction Page (`pages/1_Prediction.py`)
- Interactive sliders for all 7 soil/climate parameters
- Real-time crop recommendation on click
- Animated result card with crop details
- Radar chart of your soil parameter profile
- Input summary metrics
- Reference table of ideal parameter ranges

### 📊 Analytics Page (`pages/2_Analytics.py`)
- Dataset overview statistics
- Crop distribution bar & pie charts
- Feature distribution histograms and violin plots
- Feature boxplots by crop (all 22 crops)
- Pearson correlation heatmap
- Interactive scatter plot (choose X, Y, color axes)
- Normalized crop parameter heatmap
- Model performance — grouped bar + radar charts

### 🌱 Crop Guide Page (`pages/3_Crop_Guide.py`)
- Clickable crop card gallery
- Full crop profile: description, nutrients, seasons, soil, uses
- Nutrient requirements bar chart with error bars
- Temperature gauge chart
- Soil pH visual indicator
- Seasonal crop calendar (Kharif, Rabi, Summer, Year-round)
- Full comparison table for all 22 crops

---

## 📊 Dataset

| Property | Value |
|---|---|
| Source | Agricultural soil & crop dataset |
| Records | 2,200 |
| Features | 7 numerical |
| Classes | 22 crop types |
| Missing values | 0 |
| Train / Test split | 80% / 20% |

---

## 🛠 Tech Stack

| Library | Version | Purpose |
|---|---|---|
| **Streamlit** | ≥1.32 | Web app framework |
| **Scikit-learn** | ≥1.3 | Machine learning |
| **Pandas** | ≥2.0 | Data manipulation |
| **NumPy** | ≥1.24 | Numerical computing |
| **Plotly** | ≥5.18 | Interactive charts |

---

## 📈 Model Details

- **Algorithm:** Random Forest Classifier
- **Estimators:** 100 trees
- **Train/Test Split:** 80% / 20%
- **Accuracy:** 98.86%
- **Precision:** 98.90%
- **Recall:** 98.86%
- **F1 Score:** 98.86%
- **Cross-Validation:** Applied during training

---

## 🌿 Crop Season Guide

| Season | Crops |
|---|---|
| **Kharif (Jun–Nov)** | Rice, Maize, Pigeon Peas, Moth Beans, Mung Bean, Black Gram, Cotton, Jute |
| **Rabi (Oct–Mar)** | Chickpea, Lentil, Black Gram, Pigeon Peas |
| **Summer/Zaid** | Watermelon, Muskmelon, Mung Bean |
| **Year-round** | Banana, Papaya, Coconut, Coffee |
| **Seasonal Fruits** | Apple, Mango, Grapes, Pomegranate, Orange |

---

## 🔮 Future Enhancements

- [ ] GPS-based automatic climate data retrieval
- [ ] Multi-language support (Hindi, Tamil, Telugu)
- [ ] Crop yield prediction module
- [ ] Fertilizer recommendation system
- [ ] Disease detection from leaf images (CNN)
- [ ] Weather API integration (OpenWeatherMap)
- [ ] Mobile-responsive PWA version

---

## 👨‍💻 Author

Built as part of a Machine Learning project to demonstrate end-to-end ML development — from data analysis and model training to professional web deployment.

---

## 📄 License

This project is open-source and available under the [MIT License](LICENSE).

---

<div align="center">
  <b>🌾 CropSense AI</b> — Helping farmers make data-driven decisions<br>
  Built with ❤️ using Streamlit · Scikit-learn · Plotly · Python
</div>
