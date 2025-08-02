import google.generativeai as genai
import os
import joblib

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

def predict_with_gemini(data):
    prompt = f"""
    You are a loan officer assistant. Evaluate the customer's information and give a clear decision:
    
    Guarantor: {data['has_guarantor']}
    Owns Home: {data['owns_home']}
    Job Title: {data['job_title']}
    Monthly Income: {data['monthly_income']}
    Loan Amount Requested: {data['loan_amount']}
    
    Based on this information, should we approve or reject the loan?
    Respond with one of the following:
    
    - ACCEPT: [Include a brief reason why the loan is approved]
    - REJECT: [Include a brief reason why the loan is rejected]
    
    Format your answer clearly.
    """

    try:
        model = genai.GenerativeModel("gemini-1.5-pro")
        response = model.generate_content(prompt)
        return response.text.strip()

    except Exception as e:
        print("⚠️ Gemini API failed. Fallback triggered:", e)
        return fallback_predict(data)

def fallback_predict(data):
    features = [
        1 if data["has_guarantor"] == "yes" else 0,
        1 if data["owns_home"] == "yes" else 0,
        {"Engineer": 0, "Doctor": 1, "Teacher": 2, "Driver": 3, "Unemployed": 4}[data["job_title"]],
        data["monthly_income"],
        data["loan_amount"]
    ]

    current_dir = os.path.dirname(os.path.abspath(__file__))
    model_path = os.path.join(current_dir, "..", "model", "loan_model.pkl")

    with open(model_path, "rb") as f:
        model = joblib.load(f)

    prediction = model.predict([features])[0]

    if prediction == 1:
        return "ACCEPT: Based on the applicant’s profile and income, the loan is approved."
    else:
        return "REJECT: The loan is rejected due to insufficient guarantees or low financial standing."