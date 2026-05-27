# Simulador de captura de Pokémons usando programação assíncrona

import asyncio
import random
import time

# Região de Kanto
async def busca_pokemon_kanto():
    print("Buscando Pokémon em Kanto...")
    
    tempo = random.uniform(1, 5)
    await asyncio.sleep(tempo)

    return "Charmander"


# Região de Johto
async def busca_pokemon_johto():
    print("Buscando Pokémon em Johto...")
    
    tempo = random.uniform(1, 5)
    await asyncio.sleep(tempo)

    return "Cyndaquil"


# Região de Hoenn
async def busca_pokemon_hoenn():
    print("Buscando Pokémon em Hoenn...")
    
    tempo = random.uniform(1, 5)
    await asyncio.sleep(tempo)

    return "Torchic"


# Função principal
async def main():

    inicio = time.perf_counter()

    resultados = await asyncio.gather(
        busca_pokemon_kanto(),
        busca_pokemon_johto(),
        busca_pokemon_hoenn()
    )

    fim = time.perf_counter()

    print("\nPokémons encontrados:")
    print(f"Kanto: {resultados[0]}")
    print(f"Johto: {resultados[1]}")
    print(f"Hoenn: {resultados[2]}")

    print(f"\nTempo total: {fim - inicio:.2f} segundos")


# Executa o programa
asyncio.run(main())