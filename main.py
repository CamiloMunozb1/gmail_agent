from langchain_google_genai import ChatGoogleGenerativeAI
from google.genai.types import HttpOptions
from dotenv import load_dotenv
from reglas_agente.reglas_eliminacion import rol
import os

load_dotenv()
api_key = os.getenv('GEMINI_API_KEY')


def mover_papelera(service,mensaje_id):
    try:
        body = {
            'ids' : mensaje_id,
            'addLabelIds' : ['TRASH'],
            'removeLabelIds' : ['INBOX']
        }
        service.users().message().batchModify(
            userID='me',
            body=body
        ).execute()
    except Exception as error:
        return f'Error en el envio de los correos a la papelera: {error}.'


llm = ChatGoogleGenerativeAI(
    model="gemini-3.1-flash-lite",
    max_tokens=None,
    timeout = None,
    max_retries=2,
)

response = llm.invoke(
    rol
)

print(response.text)