from langchain.tools import tool


@tool
def delete_email(ids:list) -> list:
    try:
        if len(ids) == 0:
            return None
        return ids
    except Exception as error:
        print(f'Error en el paso de correos: {error}')