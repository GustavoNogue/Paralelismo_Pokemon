import requests
import os
import time
import threading
from queue import Queue

POKEMON_LIMIT = 1000

BASE_URL = (
    f"https://pokeapi.co/api/v2/pokemon?limit={POKEMON_LIMIT}"
)

OUTPUT_DIR = "images/1000/4_threading"

NUM_THREADS = 4

# Fila de tarefas
pokemon_queue = Queue()


# =========================
# DOWNLOAD DA IMAGEM
# =========================

def download_pokemon_image():

    while not pokemon_queue.empty():

        pokemon = pokemon_queue.get()

        pokemon_name = pokemon["name"]

        try:
            # Dados do Pokémon
            pokemon_data = requests.get(
                pokemon["url"],
                timeout=10
            ).json()

            # URL da imagem
            image_url = pokemon_data["sprites"]["front_default"]

            if image_url:

                os.makedirs(OUTPUT_DIR, exist_ok=True)

                file_path = os.path.join(
                    OUTPUT_DIR,
                    f"{pokemon_name}.png"
                )

                image_data = requests.get(
                    image_url,
                    timeout=10
                ).content

                with open(file_path, "wb") as f:
                    f.write(image_data)


        except Exception as e:
            print(f"Erro em {pokemon_name}: {e}")

        finally:
            pokemon_queue.task_done()


# =========================
# MAIN
# =========================

def main():

    response = requests.get(BASE_URL)

    pokemons = response.json()["results"]

    # Adiciona Pokémon na fila
    for pokemon in pokemons:
        pokemon_queue.put(pokemon)

    threads = []

    start_time = time.time()

    # Cria threads
    for _ in range(NUM_THREADS):

        thread = threading.Thread(
            target=download_pokemon_image
        )

        thread.start()

        threads.append(thread)

    # Espera threads terminarem
    for thread in threads:
        thread.join()

    end_time = time.time()

    total_time = end_time - start_time

    print(f"\nTempo com 4 threads: {total_time:.2f} segundos")


if __name__ == "__main__":
    main()