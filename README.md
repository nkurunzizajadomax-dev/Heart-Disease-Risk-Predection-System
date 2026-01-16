
- Name: NKURUNZIZA Jean de Dieu  
- Registration Number: 25RP21649  
- Course: ITLML 801  

1. Introduction
This project implements a machine learning–based system to predict heart disease using patient medical data. The solution integrates model training, deployment, frontend interaction, and testing in a unified environment.

2. Dataset and Features
The dataset contains  clinical features including age, chest pain type, blood pressure, cholesterol level, ECG results, and exercise-related indicators. These features are used to predict the presence or absence of heart disease.

3. Model Development
The model was developed using Scikit-learn. Data preprocessing included missing value handling, numerical scaling, and categorical encoding using OneHotEncoder. The trained model and metadata were saved for deployment.

4. System Architecture
- **Training Module:** Jupyter Notebook
- **Backend:** Flask REST API
- **Frontend:** HTML + JavaScript
- **Deployment:** Localhost Flask server

5. Testing and Validation
Three patient cases were tested across:
1. Baseline trained model
2. Flask API
3. Frontend user interface

All tests returned identical prediction results, validating correct deployment and preprocessing consistency.



6. Frontend Interface
The frontend includes:
- Complete patient input form (13 features)
- Predict button
- Color-coded prediction output
- Display of class probabilities
- Responsive design for desktop and mobile devices


7. Deployment Files
The deployment folder includes:
- Trained model file
- Feature column definitions
- Class label mappings


8. Virtual Environment
The project runs inside a Python virtual environment to ensure consistent dependency management and execution.

9. Conclusion
The Heart Disease Prediction System successfully integrates machine learning with a web-based application. The system meets all assessment requirements including testing, documentation, and deployment.

