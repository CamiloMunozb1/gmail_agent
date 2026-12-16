from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.chat_models import init_chat_model
from langgraph.checkpoint.memory import InMemorySaver
from google.genai.types import HttpOptions
from dotenv import load_dotenv
from reglas_agente.reglas_eliminacion import system_prompt
from herramientas.toolking import delete_email
from herramientas.quickstart import main
import os

load_dotenv()
api_key = os.getenv('GEMINI_API_KEY')

cheekpoint = InMemorySaver()
mensajes_id = delete_email()
service_gmail = main()


def mover_papelera(service,mensajes_id):
    try:
        body = {
            'ids' : mensajes_id,
            'addLabelIds' : ['TRASH'],
            'removeLabelIds' : ['INBOX']
        }
        service.users().message().batchModify(
            userID='me',
            body=body
        ).execute()
    except Exception as error:
        return f'Error en el envio de los correos a la papelera: {error}.'


llm = init_chat_model(
    model="gemini-3.1-flash-lite",
    temperature=0.5,
    max_tokens=2500,
    timeout = 600,
    streaming=True,
)

response = llm.invoke(
    system_prompt
)

print(response.text)