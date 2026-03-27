def filtrar_por_comparacao(lista, minimo):
    repetidos = []
    for i in range(len(lista)):
        numero_atual = lista[i]
        contador = 0
        for j in range(len(lista)):
            if lista[j] == numero_atual:
                contador += 1
        if contador >= minimo:
            ja_adicionado = False
            for r in repetidos:
                if r == numero_atual:
                    ja_adicionado = True
                    break
            if not ja_adicionado:
                repetidos.append(numero_atual)
                #dava para fazer com dicionario
    return repetidos

minha_lista = []
print("Digite os números para a lista (digite 'fim' para encerrar):")
while True:
    entrada = input("> ")
    if entrada.lower() == 'fim':
        break
    partes = entrada.replace(',', ' ').split()
    for p in partes:
        try:
            numero = int(p)
            minha_lista.append(numero)
        except ValueError:
            print(f"'{p}' não é um número válido e foi pulado.")
print(f"Números que aparecem pelo menos 2 vezes: {filtrar_por_comparacao(minha_lista, 2)}")