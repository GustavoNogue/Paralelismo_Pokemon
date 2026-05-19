import requests
import os
import time

API_URL = "https://pokeapi.co/api/v2/pokemon?limit=1000"
OUTPUT_DIR = "images/sequential1000"


def download_pokemon_image(pokemon):
    pokemon_name = pokemon["name"]

    # Obtém dados do Pokémon
    pokemon_data = requests.get(pokemon["url"]).json()

    # URL da imagem
    image_url = pokemon_data["sprites"]["front_default"]

    if image_url:
        # Baixa imagem
        image_data = requests.get(image_url).content

        # Salva imagem
        file_path = os.path.join(OUTPUT_DIR, f"{pokemon_name}.png")

        with open(file_path, "wb") as f:
            f.write(image_data)


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    start_time = time.time()

    # Lista de Pokémon
    response = requests.get(API_URL)
    data = response.json()

    for pokemon in data["results"]:
        download_pokemon_image(pokemon)

    end_time = time.time()

    total_time = end_time - start_time

    print(f"\nTempo Sequencial: {total_time:.2f} segundos")


if __name__ == "__main__":
    main()