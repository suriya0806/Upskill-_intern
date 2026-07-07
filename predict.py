import pickle
import sys
import os
from train_model import SimpleCropModel

def load_assets():
    """
    Loads model and encoders from pkl files.
    """
    model_path = "models/crop_model.pkl"
    encoders_path = "models/encoders.pkl"
    
    if not os.path.exists(model_path) or not os.path.exists(encoders_path):
        return None, None
        
    with open(model_path, "rb") as f:
        model_payload = pickle.load(f)
        
    with open(encoders_path, "rb") as f:
        encoders = pickle.load(f)
        
    return model_payload, encoders

def make_prediction(state, district, season, crop, area):
    """
    Given inputs, perform validation and return predicted crop production.
    """
    model_payload, encoders = load_assets()
    if model_payload is None:
        return {"error": "Model files not found. Please run train_model.py first."}
        
    m_type = model_payload.get('type')
    
    # Calculate production
    if m_type == 'sklearn_rf':
        try:
            import pandas as pd
            rf_model = model_payload['model']
            
            # Encode inputs using encoders
            state_enc = encoders['State_Name'].transform([state])[0]
            dist_enc = encoders['District_Name'].transform([district])[0]
            season_enc = encoders['Season'].transform([season])[0]
            crop_enc = encoders['Crop'].transform([crop])[0]
            
            # Create a dataframe to predict
            input_df = pd.DataFrame([{
                'State_Name': state_enc,
                'District_Name': dist_enc,
                'Season': season_enc,
                'Crop': crop_enc,
                'Area': float(area)
            }])
            
            pred = rf_model.predict(input_df)[0]
            return {
                "predicted_production": round(pred, 2),
                "model_type": "Random Forest Regressor (Scikit-Learn)",
                "mae": model_payload['mae'],
                "r2": model_payload['r2']
            }
        except Exception as e:
            return {"error": f"Error during scikit-learn prediction: {e}"}
            
    else: # custom_rf_mimic or similar
        try:
            mimic_model = model_payload['model']
            pred = mimic_model.predict(state, district, season, crop, float(area))
            return {
                "predicted_production": round(pred, 2),
                "model_type": "Random Forest Mimic Model (Pure Python)",
                "mae": model_payload['mae'],
                "r2": model_payload['r2']
            }
        except Exception as e:
            return {"error": f"Error during mimic model prediction: {e}"}

if __name__ == "__main__":
    # Test CLI prediction
    if len(sys.argv) >= 6:
        st = sys.argv[1]
        dt = sys.argv[2]
        se = sys.argv[3]
        cr = sys.argv[4]
        ar = float(sys.argv[5])
        
        res = make_prediction(st, dt, se, cr, ar)
        print(f"Prediction result: {res}")
    else:
        print("Usage: python3 predict.py <State> <District> <Season> <Crop> <Area>")
        print("Example: python3 predict.py \"Uttar Pradesh\" \"Bulandshahr\" \"Rabi\" \"Wheat\" 1000")
