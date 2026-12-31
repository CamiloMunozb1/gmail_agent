from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
from reglas_agente.reglas_eliminacion import system_prompt
from decimal import Decimal
import os

load_dotenv()
api_key = os.getenv('GEMINI_API_KEY')



def listado_de_correos(service):
    lista_id = []
    resultado = service.users().messages().list(userId="me",q='unread',maxResults=50).execute()
    mensajes = resultado.get('messages',[])
    for mensaje in mensajes:
        ids = mensaje['id']
        if ids:
            lista_id.append(ids)
    lectura_del_correo(service,lista_id)
    return lista_id


def lectura_del_correo(service,lista_id):
    for ids in lista_id:
        correos = service.users().messages().get(userId="me",id=ids,format="metadata",metadataHeaders=["From","Subject"]).execute()
        if 'UNREAD' in correos['labelIds'] and 'CATEGORY_UPDATES' in correos['labelIds']:
            ids = correos['id']
            remitente = correos['payload']['headers'][0]['value']
            asunto = correos['payload']['headers'][1]['value']
            internaldate = correos['internalDate']
            promt = {
                "id" : ids,
                "remitente" : remitente,
                "asunto" : asunto,
                "categorias" : "notificaciones",
                "dias_desde_recepcion" : internaldate,
                "leido" : False,
                "destacado" : False,
                "importante" : False
            }
            print(promt)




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


llm = ChatGoogleGenerativeAI(
    model="gemini-3.1-flash-lite",
    max_tokens=2500,
    timeout = 600,
    streaming=True,
)

response = llm.invoke(
    system_prompt
)

