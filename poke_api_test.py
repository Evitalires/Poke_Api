import requests
import json

BASE_URL = "https://pokeapi.co/api/v2/pokemon/"

def safe_get_json(url):
    """Hace GET y devuelve dict JSON o None si falla."""
    try:
        r = requests.get(url, timeout=10)
        r.raise_for_status()               # lanza HTTPError si status != 200
        return r.json()                    # puede lanzar JSONDecodeError
    except requests.RequestException as e:
        print(f"Error en la petición a {url}: {e}")
    except json.JSONDecodeError as e:
        print(f"Respuesta no es JSON válido desde {url}: {e}")
    return None

# Obtener la primera página de Pokémon
root = safe_get_json(BASE_URL)
print(root)
pokemons = root.get("results", [])

# if not root:
#     print("No se pudo obtener la lista de pokémones.")
# else:
#     pokemons = root.get("results", [])
#     for p in pokemons:
#         nombre = p.get("name")
#         print("Nombre:", nombre)

#         detalles = safe_get_json(p.get("url"))
#         if not detalles:
#             print("  No se pudieron obtener detalles.")
#             continue

#         tipos = detalles.get("types", [])
#         # tipos es una lista; cada elemento tiene la forma {'slot':..., 'type': {'name':..., 'url':...}}
#         nombres_tipos = [t.get("type", {}).get("name") for t in tipos if t.get("type")]
#         if nombres_tipos:
#             print("  Tipos:", ", ".join(nombres_tipos))
#         else:
#             print("  Tipos: (ninguno encontrado)") 
# # 
