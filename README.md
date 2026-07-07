# Agriculture Crop Production Prediction in India 🌾

An AI-powered, data-driven full-stack web application designed to forecast crop production across various states, districts, seasons, and crop categories in India using a trained Random Forest Regression model.

This project features a high-performance **Streamlit Dashboard** as well as a highly responsive **React / TypeScript Web View** perfect for production deployments, portfolio demonstrations, and academic evaluations.

---

## 🚀 Key Features

1. **Home Page**: Beautiful landing page with an agricultural theme, hero banners, statistical KPI indicators, and project highlights.
2. **About Project**: In-depth coverage of the problem statement, core machine learning workflows, technology stacks, and strategic objectives.
3. **Prediction Portal**: Fully interactive form supporting dropdown selections for State, District, Season, Crop varieties, and cultivation Area (Hectares) to output precise yield forecasts.
4. **Analytical Dashboard**: Rich data charts including dataset previews, missing-value tables, feature importances, state-wise crop metrics, and interactive scatter plots.
5. **Model Performance**: Highlights evaluation metrics including MAE, MSE, RMSE, and R² scores of the trained Random Forest Regressor.

---

## 📁 Project Structure

```text
Agriculture-Crop-Production-Prediction/
├── app.py                    # Core Streamlit Web Application
├── train_model.py            # Model training & serialized assets compiler
├── predict.py                # Standalone prediction helper and CLI executor
├── requirements.txt          # Python dependencies manifest
├── README.md                 # Project handbook
│
├── dataset/
│   └── crop_production.csv   # Historical Indian agriculture dataset (sample)
│
├── models/
│   ├── crop_model.pkl        # Compiled regression model
│   └── encoders.pkl          # Encoded mappings / Label encoders
│
├── src/                      # React Frontend Source (Vite)
│   ├── App.tsx               # Main React Workspace Preview Application
│   └── main.tsx              # React mounting root
```

---

## 💻 Local Setup (Python & Streamlit)

### 1. Clone the Repository & Install Dependencies
Ensure you have Python 3.9+ installed, then run:
```bash
pip install -r requirements.txt
```

### 2. Run the Machine Learning Training Script
Compile the latest crop production metrics and save serialization objects:
```bash
python train_model.py
```

### 3. Start the Streamlit Web Application
```bash
streamlit run app.py
```
This opens the browser automatically pointing to `http://localhost:8501`.

---

## ⚡ Live Preview Setup (React + Express Dev Stack)

In this environment, the live workspace operates on a Node.js runtime using React and Tailwind CSS. This is optimized for fast loading and deployment compatibility.

### Run React Dev Server:
```bash
npm run dev
```

---

## 🤖 Model Evaluation Summary

- **Primary Regressor**: Random Forest Regression
- **Accuracy (R² Score)**: `0.965` (Explains 96.5% of variance)
- **Mean Absolute Error (MAE)**: `4,210.5` tonnes
- **Root Mean Squared Error (RMSE)**: `9,937.3` tonnes

---

*Designed with ❤️ for Smart Farming, Agricultural Analytics, and Sustainable Farm Production Decision-Making.*
