
# 🌾 AgriSense Cloud

### Intelligent Agricultural Analytics Platform

AgriSense Cloud is a machine learning-based agricultural analytics platform designed to support data-driven farming decisions through crop yield prediction, disease detection and satellite-based vegetation monitoring.

## 🚀 Key Features

- Crop yield prediction using machine learning
- Crop leaf disease detection using deep learning
- Satellite-based vegetation analysis
- Simulated IoT sensor data processing
- Agricultural data visualization
- Interactive Streamlit dashboard

## 🏗️ System Architecture

```mermaid
flowchart TD
    A[Soil, Weather, IoT and Satellite Data] --> B[Data Preprocessing]
    B --> C[Machine Learning Models]
    B --> D[Vegetation Indices]
    E[Crop Leaf Images] --> F[Image Preprocessing]
    F --> G[MobileNetV2]
    C --> H[Streamlit Dashboard]
    D --> H
    G --> H
    H --> I[Agricultural Insights]
```

## 🧠 Machine Learning Models

| Model | Purpose |
|---|---|
| Random Forest | Crop yield prediction |
| XGBoost | Predictive analytics |
| ANN | Agricultural data prediction |
| MobileNetV2 | Crop disease detection |

## 🛰️ Vegetation Indices

- NDVI — Vegetation health
- EVI — Enhanced vegetation monitoring
- NDWI — Water content analysis
- SAVI — Soil-adjusted vegetation analysis
- NDRE — Chlorophyll monitoring

## 🛠️ Technology Stack

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![TensorFlow](https://img.shields.io/badge/TensorFlow-FF6F00?style=for-the-badge&logo=tensorflow&logoColor=white)
![Scikit-learn](https://img.shields.io/badge/Scikit_Learn-F7931E?style=for-the-badge&logo=scikitlearn&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-013243?style=for-the-badge&logo=numpy&logoColor=white)

## 📊 Model Evaluation

Regression metrics:
- MAE
- RMSE
- R² Score

Classification metrics:
- Accuracy
- Precision
- Recall
- F1 Score

## 🎯 Applications

- Precision agriculture
- Crop health monitoring
- Disease detection
- Agricultural productivity analysis
- Farm decision support

## 🔮 Future Enhancements

- Real-time physical IoT sensor integration
- Scalable cloud infrastructure
- Mobile application support
- Multilingual farmer assistance

## 👥 Project Information

Academic Team Project

B.Tech Computer Science and Engineering

Bharath Institute of Higher Education and Research, Chennai

---

Developed to support intelligent, sustainable and data-driven agriculture.
