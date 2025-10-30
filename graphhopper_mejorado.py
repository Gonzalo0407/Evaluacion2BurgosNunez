import requests

API_KEY = "82c71508-a790-476a-bf9a-5b3f71e2e7e9"
GEOCODE_URL = "https://graphhopper.com/api/1/geocode"
ROUTE_URL = "https://graphhopper.com/api/1/route"

print("=== Programa de Geolocalización con GraphHopper ===")
print("Ingrese 's' o 'salir' para terminar el programa.\n")

def obtener_coordenadas(lugar):
    """Convierte una dirección en coordenadas usando la API de geocodificación"""
    params = {"q": lugar, "key": API_KEY, "locale": "es"}
    response = requests.get(GEOCODE_URL, params=params)
    data = response.json()

    if "hits" in data and len(data["hits"]) > 0:
        lat = data["hits"][0]["point"]["lat"]
        lon = data["hits"][0]["point"]["lng"]
        return (lat, lon)
    else:
        print(f"No se pudieron obtener coordenadas para: {lugar}")
        return None
while True:
    origen = input("Ingrese la ubicación de origen (ej.: 'Santiago, Chile') o 's' para salir: ")
    if origen.lower() in ["s", "salir"]:
        print("Saliendo del programa... ¡Hasta luego!")
        break

    destino = input("Ingrese la ubicación de destino (ej.: 'Valparaíso, Chile') o 's' para salir: ")
    if destino.lower() in ["s", "salir"]:
        print("Saliendo del programa... ¡Hasta luego!")
        break

    coord_origen = obtener_coordenadas(origen)
    coord_destino = obtener_coordenadas(destino)

    if not coord_origen or not coord_destino:
        print("No se pudieron obtener coordenadas válidas. Intente nuevamente.\n")
        continue

    params = {
        "point": [f"{coord_origen[0]},{coord_origen[1]}", f"{coord_destino[0]},{coord_destino[1]}"],
        "vehicle": "car",
        "locale": "es",
        "instructions": "true",
        "key": API_KEY
    }

    response = requests.get(ROUTE_URL, params=params)

    if response.status_code != 200:
        print("❌ Error al obtener la ruta:", response.status_code, response.text)
        continue

    data = response.json()

    if "paths" not in data or not data["paths"]:
        print("No se encontró una ruta entre los puntos indicados.\n")
        continue

    ruta = data["paths"][0]
    distancia_km = ruta["distance"] / 1000
    tiempo_min = ruta["time"] / 60000

    print("\n=== Resultados del viaje ===")
    print(f"Distancia total: {distancia_km:.2f} km")
    print(f"Tiempo estimado: {tiempo_min:.2f} minutos\n")

    print("=== Instrucciones paso a paso ===")
    for i, instruccion in enumerate(ruta["instructions"], start=1):
        texto = instruccion["text"]
        distancia = instruccion["distance"] / 1000
        print(f"{i}. {texto} ({distancia:.2f} km)")

    print("\n---------------------------------------------\n")

