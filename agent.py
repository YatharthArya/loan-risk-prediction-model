from dotenv import load_dotenv
import os
from openai import OpenAI

# Load environment variables
load_dotenv()

# Get API key
api_key = os.getenv("OPENAI_API_KEY")

# Initialize OpenRouter client
client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=api_key
)

# 🔹 AI Decision Function
def ai_decision(data):
    prompt = f"""
You are a banking AI loan approval agent.

Analyze the applicant and give output in STRICT format:

Decision: <Approve / Reject / Ask More Info>

Reason:
- Clear explanation in 2–3 lines
- Proper spacing and punctuation
- Do NOT merge words or numbers

Data:
{data}
"""

    try:
        response = client.chat.completions.create(
            model="openrouter/auto",
            messages=[{"role": "user", "content": prompt}]
        )

        result = response.choices[0].message.content

        # 🔥 Fix formatting issues
        if "Reason:" in result:
            result = result.replace("Reason:", "\n\nReason:\n")

        if "Decision:" in result:
            result = result.replace("Decision:", "Decision:\n")

        return result.strip()

    except Exception as e:
        return "⚠️ AI service unavailable. Using fallback decision."


# 🔹 Main Agent Function
def loan_agent(income, credit_score, loan_amount, employment):

    # Rule 1: Low credit score
    if credit_score < 600:
        return "❌ Rejected\n\nReason:\nCredit score is below acceptable threshold."

    # Rule 2: Low income
    if income < 20000:
        return "⚠️ Ask More Info\n\nReason:\nIncome is too low to assess loan eligibility confidently."

    # Rule 3: High risk check
    if loan_amount > income * 10:
        return "⚠️ Ask More Info\n\nReason:\nLoan amount is too high compared to income (high risk)."

    if credit_score >= 700 and loan_amount <= income * 5:
        return "✅ Approved\n\nReason:\nStrong credit score and loan amount is manageable compared to income."
    

      
    # AI decision
    data = f"""
Income: {income}
Credit Score: {credit_score}
Loan Amount: {loan_amount}
Employment: {employment}
"""

    return ai_decision(data)