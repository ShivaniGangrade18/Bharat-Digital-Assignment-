🌾 AI-Powered Crop Recommendation System (Using data.gov.in API)
🚀 Project Overview

This project aims to recommend the best crop to grow in a given region based on soil parameters, rainfall, temperature, and district-level agricultural data fetched from the Government of India’s data.gov.in API.
It uses machine learning to analyze the environmental and soil conditions, helping farmers make data-driven decisions and increase productivity.

##Features
Fetch real-time agriculture & rainfall data using data.gov.in APIs.
Analyze temperature, soil nutrients (N, P, K), and rainfall data.
Use a Machine Learning model to predict the most suitable crop.
Simple Flask web app interface for user input and displaying results.
Can be extended with AI chat assistant for farmer queries.

##API Used

From the data.gov.in API Portal
, use one of the following:

Agriculture Crop Production Dataset API
👉 Dataset: District-wise Crop Production Statistics (Ministry of Agriculture & Farmers Welfare)
Example URL:

https://api.data.gov.in/resource/9ef84268-d588-465a-a308-a864a43d0070?api-key=YOUR_API_KEY&format=json&limit=10


(You can replace limit and add filters like state_name or district_name)

##Tech Stack

Frontend: HTML, CSS, JavaScript

Backend: Python (Flask)

API Source: data.gov.in Agriculture API

ML Libraries: scikit-learn, pandas, numpy

Data Visualization: Matplotlib/Plotly (optional)
##Machine Learning Logic

Input features:

Nitrogen (N)

Phosphorus (P)

Potassium (K)

Temperature (°C)

Humidity (%)

Rainfall (mm)

pH value of soil

Output:

Recommended crop (e.g., Rice, Wheat, Maize, etc.)

The model is trained on a public crop dataset (you can use Kaggle’s Crop Recommendation Dataset
 for local training).

 ##Future Enhancements

Integrate AI chatbot for farmer Q&A (using Gemini or Llama API).

Add voice input in local languages for accessibility.

Include fertilizer recommendations.

Deploy on Render / Railway / AWS Lambda.