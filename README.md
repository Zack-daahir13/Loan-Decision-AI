

# 💰 Loan Decision AI

An intelligent AI module that helps banks or financial institutions determine whether a loan applicant should be **Accepted ✅** or **Rejected ❌** — based on the applicant's data.

## 🚀 Features

- 🔍 Analyzes applicant data using trained AI model
- 🧠 Uses machine learning to make accurate decisions
- 💬 Supports Google Generative AI for reasoning explanations
- 🌐 Built with Streamlit for interactive UI
- 📊 Utilizes Pandas and Scikit-learn for data handling and model building

## 🛠️ Technologies Used

- `Streamlit` – For frontend web interface
- `Pandas` – Data manipulation
- `Scikit-learn` – Machine learning (model training and evaluation)
- `Google Generative AI` – To explain the loan decision
- `Python` – Main language

## 🧠 Model Training

The AI model is already **trained** using historical loan decision data. The model is integrated into the application and connected to a **secured API**.


## ▶️ How to Run Locally

````md
```bash
git clone https://github.com/Zack-daahir13/loan_decision_ai.git
cd loan_decision_ai
pip install -r requirements.txt
streamlit run app.py
````

Make sure you add your API key for Google Generative AI in your environment variables.

## 🔐 Environment Variables

Create a `.env` file with your key:

```env
GEMINI_API_KEY=your_google_api_key_here
```

## 🧪 Example Output

```json
{
  "loan_status": "Rejected",
  "reason": "Low income and high credit risk"
}
```

## 📬 Contact

Created by **Zack Daahir**
📧 Email: [zackdaahir909@gmail.com](mailto:zackdaahir909@gmail.com)

---

### 📌 Note:

This project is for educational and demo purposes. For production use, ensure to implement full data validation and security compliance.

```
