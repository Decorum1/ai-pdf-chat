import requests
import PyPDF2

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL = "llama3.2"

print("AI PDF Chat")
print("-----------")

pdf_name = input("Enter PDF file name, e.g. sample.pdf: ")

text = ""

with open(pdf_name, "rb") as file:
    reader = PyPDF2.PdfReader(file)

    for page in reader.pages:
        page_text = page.extract_text()
        if page_text:
            text += page_text + "\n"

question = input("\nAsk a question about the PDF: ")

prompt = f"""
You are a helpful AI assistant.

Use ONLY the PDF text below to answer the question.
If the answer is not in the PDF, say:
"The answer is not found in the PDF."

PDF Text:
{text}

Question:
{question}

Answer:
"""

response = requests.post(
    OLLAMA_URL,
    json={
        "model": MODEL,
        "prompt": prompt,
        "stream": False
    }
)

if response.status_code == 200:
    print("\nAI ANSWER:\n")
    print(response.json()["response"])
else:
    print("Error:", response.text)
