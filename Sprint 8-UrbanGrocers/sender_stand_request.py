
import requests
import configuration
import data

# Envía la solicitud HTTP para registrar un nuevo usuario
def post_new_user(user_body):
    direccion_url = configuration.URL_SERVICE + configuration.CREATE_USER_PATH
    encabezados = {"Content-Type": "application/json"}
    return requests.post(direccion_url, json=user_body, headers=encabezados)

# Registra un usuario y extrae de forma dinámica el token de autenticación
def get_new_user_token():
    respuesta = post_new_user(data.CUERPO_USUARIO)
    token_autenticacion = respuesta.json()["authToken"]
    return token_autenticacion

# Envía la solicitud HTTP para crear un kit personal asignado al usuario
def post_new_client_kit(kit_body, auth_token):
    direccion_url = configuration.URL_SERVICE + configuration.CREATE_KIT_PATH
    encabezados = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {auth_token}"
    }
    return requests.post(direccion_url, json=kit_body, headers=encabezados)