import requests
BASE_URL = "https://reqres.in/api/users"

def parse_response(response):
    """Maneja las respuestas HTTP e imprime mensajes formateados."""
    status = response.status_code
    
    if status == 200:
        print("[200 OK] Operación realizada con éxito.")
        return response.json()
    elif status == 201:
        print("[201 Created] Dispositivo creado correctamente.")
        return response.json()
    elif status == 400:
        print("[400 Bad Request] Datos inválidos en la petición.")
    elif status == 401:
        print("[401 Unauthorized] No autorizado. Verifica tus credenciales/token.")
    elif status == 404:
        print("[404 Not Found] Dispositivo o recurso no encontrado.")
    elif status >= 500:
        print(f"[{status} Server Error] Error interno en el servidor remoto.")
    else:
        print(f"[{status}] Respuesta no contemplada.")
    return None


BASE_URL = "https://reqres.in/api/users"

def parse_response(response):
    """Maneja las respuestas HTTP e imprime mensajes formateados."""
    status = response.status_code
    
    if status == 200:
        print("[200 OK] Operación realizada con éxito.")
        return response.json()
    elif status == 201:
        print("[201 Created] Dispositivo creado correctamente.")
        return response.json()
    elif status == 400:
        print("[400 Bad Request] Datos inválidos en la petición.")
    elif status == 401:
        print("[401 Unauthorized] No autorizado. Verifica tus credenciales/token.")
    elif status == 404:
        print("[404 Not Found] Dispositivo o recurso no encontrado.")
    elif status >= 500:
        print(f"[{status} Server Error] Error interno en el servidor remoto.")
    else:
        print(f"[{status}] Respuesta no contemplada.")
    return None

# 1. AGREGAR DISPOSITIVO
def add_device(hostname, ip_address, role):
    payload = {
        "name": hostname,
        "job": f"IP: {ip_address} | Role: {role}"
    }
    response = requests.post(BASE_URL, json=payload)
    return parse_response(response)

# 2. LISTAR DISPOSITIVOS 
def get_devices(page=1):
    response = requests.get(f"{BASE_URL}?page={page}")
    return parse_response(response)

# 3. ACTUALIZAR DISPOSITIVO 
def update_device(device_id, hostname, status):
    payload = {
        "name": hostname,
        "job": f"Status: {status}"
    }
    response = requests.put(f"{BASE_URL}/{device_id}", json=payload)
    return parse_response(response)

# 4. ELIMINAR DISPOSITIVO
def delete_device(device_id):
    response = requests.delete(f"{BASE_URL}/{device_id}")
    if response.status_code == 204:
        print(f"[204 No Content] Dispositivo {device_id} eliminado exitosamente.")
        return True
    return parse_response(response)

if __name__ == "__main__":
    print("--- 1. POST: Creando dispositivo ---")
    add_device("Switch-Access-01", "10.0.0.5", "Switch")

    print("\n--- 2. GET: Consultando dispositivos ---")
    get_devices()

    print("\n--- 3. PUT: Actualizando dispositivo ---")
    update_device(2, "Router-Core-01", "maintenance")

    print("\n--- 4. DELETE: Eliminando dispositivo ---")
    delete_device(2)
def add_device(hostname, ip_address, role):
    payload = {
        "name": hostname,
        "job": f"IP: {ip_address} | Role: {role}"
    }
    response = requests.post(BASE_URL, json=payload)
    return parse_response(response)

# 2. LISTAR DISPOSITIVOS
def get_devices(page=1):
    response = requests.get(f"{BASE_URL}?page={page}")
    return parse_response(response)

# 3. ACTUALIZAR DISPOSITIVO 
def update_device(device_id, hostname, status):
    payload = {
        "name": hostname,
        "job": f"Status: {status}"
    }
    response = requests.put(f"{BASE_URL}/{device_id}", json=payload)
    return parse_response(response)

#4. ELIMINAR DISPOSITIVO
def delete_device(device_id):
    response = requests.delete(f"{BASE_URL}/{device_id}")
    if response.status_code == 204:
        print(f"[204 No Content] Dispositivo {device_id} eliminado exitosamente.")
        return True
    return parse_response(response)

if __name__ == "__main__":
    print("--- 1. POST: Creando dispositivo ---")
    add_device("Switch-Access-01", "10.0.0.5", "Switch")

    print("\n--- 2. GET: Consultando dispositivos ---")
    get_devices()

    print("\n--- 3. PUT: Actualizando dispositivo ---")
    update_device(2, "Router-Core-01", "maintenance")

    print("\n--- 4. DELETE: Eliminando dispositivo ---")
    delete_device(2)
