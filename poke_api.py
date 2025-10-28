import requests
import json

url = "https://pokeapi.co/api/v2/pokemon/"

def request_url(url):
    respuesta = requests.get(url).json()
    return respuesta
def pokemonExiste (pokemons, name_pokemon):
    for pokemon in pokemons:
        if name_pokemon.lower() == pokemon["name"].lower():
            return pokemon
    print("El pokemon no existe")
    nuevo_pokemon = input("Escriba el pokemon para buscar nuevamente:" )
    return pokemonExiste(pokemons, nuevo_pokemon)

pokemons_data = request_url(url)
pokemons = pokemons_data["results"]


#1. Obtener Información sobre un Pokémon Específico:
pokemon_user = input("Escriba el pokemon para buscar su tipo: ")
pokemon_user_type = False
pokemon = pokemonExiste(pokemons, pokemon_user)
pokemon_detail = request_url(pokemon["url"])
tipos = []

for type in pokemon_detail["types"]:
    tipos.append(type["type"]["name"].capitalize())
    pokemon_user_type =  ", ".join(tipos)
if pokemon_user_type != False:
    print("Nombre", pokemon["name"])
    print("Tipo: ", pokemon_user_type)
else:
    print("Pokemon", pokemon_user.capitalize(), " no existe")

#2. Simulador de Batalla de Pokémon:
def show_stats_pokemon(pokemon):
    pokemon_attack = ""
    pokemon_detail = request_url(pokemon["url"])
    for stat in pokemon_detail["stats"]:
        nombre = stat["stat"]["name"]
        valor = stat["base_stat"]
        if nombre == "attack":
            pokemon_attack = valor
        print(nombre.capitalize() , " ", valor)
        print(valor)
    return valor

pokemon1_user = input("Para simular una batalla pokemon, escriba el primer pokemon: ")
pokemon1_user = pokemonExiste(pokemons, pokemon1_user)
pokemon2_user = input("Ahora escriba el segundo pokemon: ")
pokemon2_user = pokemonExiste(pokemons, pokemon2_user)
pokemon1_user_attack = show_stats_pokemon(pokemon1_user)
pokemon2_user_attack = show_stats_pokemon(pokemon2_user)

print("Empieza la batalla entre: ", 
        pokemon1_user["name"], " y ",
        pokemon2_user["name"])

print("El ataque de ",  pokemon1_user["name"], "es: ", pokemon1_user_attack)
print("El ataque de ",  pokemon2_user["name"], "es: ", pokemon2_user_attack)

if pokemon1_user_attack > pokemon2_user_attack:
    print("El pokemon: 🔥",  pokemon1_user["name"], "ha ganado.")
elif pokemon1_user_attack < pokemon2_user_attack:
    print("El pokemon: 🔥",  pokemon2_user["name"], "ha ganado.")
else:
    print("El pokemon: 🤝",  pokemon1_user["name"], " y ",  pokemon2_user["name"], "...Han empatado")
