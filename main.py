import joblib
import pandas as pd

# Load the trained model
model = joblib.load(r'C:\Users\dheer\OneDrive\Desktop\krishna_program\pbl_python\model.pkl')

def predict_disease(input_data):
    input_df = pd.DataFrame([input_data])
    input_df = pd.get_dummies(input_df)
    model_features = joblib.load(r'C:\Users\dheer\OneDrive\Desktop\krishna_program\pbl_python\features.pkl')
    input_df = input_df.reindex(columns=model_features, fill_value=0)
    prediction = model.predict(input_df)
    return prediction[0]

# Example
if __name__ == "__main__":
    
    '''
    input_data = {
    "Symptom_1": "skin_rash",
    "Symptom_2": "nodal_skin_eruptions",
    "Symptom_3": "shivering",
    "Symptom_4": "chills",
    "Symptom_5": "joint_pain",
    "Symptom_6": "stomach_pain",
    "Symptom_7": "acidity",
    "Symptom_8": "ulcers_on_tongue",
    "Symptom_9": "muscle_wasting",
    "Symptom_10": "vomiting",
    "Symptom_11": "burning_micturition",
    "Symptom_12": "spotting_urination",
    "Symptom_13": "fatigue",
    "Symptom_14": "weight_gain",
    "Symptom_15": "anxiety",
    "Symptom_16": "cold_hands_and_feets",
    "Symptom_17": "mood_swings",
    "Symptom_18": "weight_loss",
}
'''
    input_data = {
    "Symptom_1": "itching",
    "Symptom_2": "skin_rash",
    "Symptom_3": "nodal_skin_eruptions",
    "Symptom_4": "dischromic_patches",
    "Symptom_5": "high_fever",
    "Symptom_6": "blister",
    "Symptom_7": "fatigue",
    "Symptom_8": "weight_loss",
    "Symptom_9": "sweating",
    "Symptom_10": "joint_pain",
    "Symptom_11": "stomach_pain",
    "Symptom_12": "vomiting",
    "Symptom_13": "headache",
    "Symptom_14": "nausea",
    "Symptom_15": "loss_of_appetite",
    "Symptom_16": "chills",
    "Symptom_17": "yellowish_skin",
    "Symptom_18": "dark_urine",
}
    predicted_disease = predict_disease(input_data)
    print(f"Predicted Disease: {predicted_disease}")