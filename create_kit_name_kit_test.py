import pytest
import sender_stand_request
import data


# Cambia de manera segura el parámetro 'name' dentro del cuerpo del kit sin alterar el origen
def get_kit_body(name):
    diccionario_copia = data.CUERPO_KIT_BASE.copy()
    diccionario_copia["name"] = name
    return diccionario_copia


# Realiza las aserciones para los casos de prueba exitosos (Código de estado 201)
def positive_assert(kit_body):
    token_autenticacion = sender_stand_request.get_new_user_token()
    respuesta = sender_stand_request.post_new_client_kit(kit_body, token_autenticacion)

    # Valida el código de estado esperado
    assert respuesta.status_code == 201
    # Valida el contenido de la respuesta (el nombre coincide)
    assert respuesta.json()["name"] == kit_body["name"]


# Realiza las aserciones para los casos de error esperados (Código de estado 400)
def negative_assert_code_400(kit_body):
    token_autenticacion = sender_stand_request.get_new_user_token()
    respuesta = sender_stand_request.post_new_client_kit(kit_body, token_autenticacion)

    # Valida el código de estado esperado para errores
    assert respuesta.status_code == 400
    # Valida que la respuesta contenga el mensaje de error estructurado de la API
    assert respuesta.json()["code"] == 400
    assert respuesta.json()["message"] == "No se han aprobado todos los parámetros requeridos"


# --- SUITE DE PRUEBAS (LISTA DE COMPROBACIÓN) ---

# 1. El número permitido de caracteres (1)
def test_create_kit_1_letter_in_name_get_success_response():
    cuerpo_kit = get_kit_body("a")
    positive_assert(cuerpo_kit)


# 2. El número permitido de caracteres (511)
def test_create_kit_511_letter_in_name_get_success_response():
    cuerpo_kit = get_kit_body(data.NOMBRE_LIMITE_511)
    positive_assert(cuerpo_kit)


# 3. El número de caracteres es menor que la cantidad permitida (0)
def test_create_kit_empty_name_get_error_response():
    cuerpo_kit = get_kit_body("")
    negative_assert_code_400(cuerpo_kit)


# 4. El número de caracteres es mayor que la cantidad permitida (512)
def test_create_kit_512_letter_in_name_get_error_response():
    cuerpo_kit = get_kit_body(data.NOMBRE_LIMITE_512)
    negative_assert_code_400(cuerpo_kit)


# 5. Se permiten caracteres especiales
def test_create_kit_special_symbol_in_name_get_success_response():
    cuerpo_kit = get_kit_body('"№%@",')
    positive_assert(cuerpo_kit)


# 6. Se permiten espacios
def test_create_kit_space_in_name_get_success_response():
    cuerpo_kit = get_kit_body(" A Aaa ")
    positive_assert(cuerpo_kit)


# 7. Se permiten números
def test_create_kit_number_in_name_get_success_response():
    cuerpo_kit = get_kit_body("123")
    positive_assert(cuerpo_kit)


# 8. El parámetro no se pasa en la solicitud
def test_create_kit_no_name_in_body_get_error_response():
    cuerpo_vacio = {}
    negative_assert_code_400(cuerpo_vacio)


# 9. Se ha pasado un tipo de parámetro diferente (número)
def test_create_kit_number_type_in_name_get_error_response():
    cuerpo_kit = get_kit_body(123)
    negative_assert_code_400(cuerpo_kit))