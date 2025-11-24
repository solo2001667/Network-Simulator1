# Smart Network Quality Simulator

A smart network quality simulator using **Experimental Random Forest** + **Flask**.

This project allows users to input network features and predict the expected **throughput** using a pre-trained Random Forest model.

   **Note:** This is an **experimental version** of the simulator. Users should have a basic understanding of the input features to properly use the tool and interpret the results.


---

## Project Structure

- `app.py`: Flask backend server
- `templates/`: HTML files
- `static/`: CSS, JS, and images
-  Pre-trained model and Scalers :
     -rf_model.pkl
     -scaler_X.pkl
     -scaler_y.pkl


---

## How to Run
1. You must download rf_model.pkl from this link and place it inside the network-simulator file for the website to work.
**The link :: https://drive.google.com/file/d/1K18ciGKwGe2Gs5mJPtyy1QyfUNsm9BKX/view?usp=sharing

2. **Install dependencies**:
   pip install -r requirements.txt
3. **Run the Flask server**:
  python app.py
4. **run in browser** :
http://127.0.0.1:5000



    