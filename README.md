# Zomato
Restaurant Insights App – An interactive tool featuring a Power BI dashboard for restaurant trends, a  recommender for suggesting similar eateries, and a PyTorch-powered model to predict ratings from restaurant features, all in one streamlined Streamlit interface.

# Restaurant Insights App

An all-in-one **Streamlit** application that combines powerful data visualization, smart restaurant recommendations, and AI-driven rating predictions.

##  Features

- **Power BI Dashboard**  
  Explore restaurant trends and insights through interactive visuals embedded directly in the app.

- **Restaurant Recommendation System**  
  Suggest similar eateries using **cosine similarity**, helping users discover related restaurants effortlessly.

- **Rating Prediction Model**  
  Built with **PyTorch**, this module predicts restaurant ratings based on key features like cost, delivery options, price range, and more.

##  Tech Stack
- **Streamlit** – Frontend interface  
- **Power BI** – Dashboarding and analytics  
- **Python & NumPy** – Data handling and preprocessing  
- **Sklearn (cosine similarity)** – Recommendation engine  
- **PyTorch** – Regression model for ratings

##  Getting Started

1. **Clone the repository**  
   ```bash
   git clone https://github.com/BhavyaP2007/Zomato.git
   cd Zomato
2. **Run the main file**
   streamlit run gui.py

Files such as rating_prediction.py and recommendation.py have the backend for prediction and recommendations.
Currency.py has been used for conversion of different currencies to USD for uniformity.

Libraries Used :

requests
pandas
pathlib
scikit-learn
numpy
torch
matplotlib
streamlit   
