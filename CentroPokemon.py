#Algoritmo de Centro Pokemon.
#Por: Andrey Feitosa de Sousa.

Pikachu = {
    "Nome" : "Pikachu",
    "vida" : 110,
    "tipo" : "Eletrico"
}

Charmander = {
    "Nome" : "Charmander",
    "vida" : 125,
    "tipo" : "Fogo"
}

Bulbassaur = {
    "Nome" : "Bulbassaur",
    "vida" : 130,
    "tipo" : "Planta"
}

pokemons = [Pikachu , Charmander , Bulbassaur]

print("Olá treinador, aqui estão os pokemons iniciais para sua jornada. ")

for i, pokemon in enumerate(pokemons, start=1):
    print(f"{i} - {pokemon['Nome']}")

escolha_certa = False

while not escolha_certa:
    try:
        escolha = int(input("Escolha o seu inicial, Digite o número correspondente a sua escolha."))
    except ValueError:
        print("Caractere inválido!")


    if escolha < 1 or escolha > len(pokemons): 
        print("Escolha inválida. Tente novamente.")
    else:
        escolha_certa = True
        pokemon_escolhido = pokemons[escolha - 1]

print(f"Parabéns você escolheu o: {pokemon_escolhido['Nome']}")
print(f"Aqui os status de seu pokemon: {pokemon_escolhido['Nome']}  Vida: {pokemon_escolhido['vida']}  Tipo: {pokemon_escolhido['tipo']}")





