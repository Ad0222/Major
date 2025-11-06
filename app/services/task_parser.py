from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
import os

os.environ["OPENAI_API_KEY"] = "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"

# llm = ChatOpenAI(model="gpt-3.5-turbo", temperature=0)
llm = ChatOpenAI(
    model="gpt-3.5-turbo",
    temperature=0,
    openai_api_base="https://openrouter.ai/api/v1"   # ⚠️ ye line bohot important hai
)
prompt = ChatPromptTemplate.from_template("""
You are an intelligent task analyzer for a To-Do AI system.
Read the user's natural language task and extract:
1. task_type (like flight_booking, email, payment, reminder)
2. date/time if mentioned
3. city/from/to if mentioned
4. any important details.

Return result strictly in JSON format like this:
{{
  "task_type": "string",
  "details": {{
      "from": "string (if any)",
      "to": "string (if any)",
      "date": "string (if any)",
      "time": "string (if any)"
  }},
                                          "estimated_cost": "₹4500",
  "requires_payment_confirmation": true
}}

Task: {user_task}
""")

def parse_task(user_task: str):
    msg = prompt.format_messages(user_task=user_task)
    response = llm.invoke(msg)
    return response.content
