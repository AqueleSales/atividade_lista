import itertools


lista = []
print("Digite os números para a lista (digite 'fim' para encerrar):")
while True:
    entrada = input("> ")
    if entrada.lower() == 'fim':
        break
    partes = entrada.replace(',', ' ').split()
    for p in partes:
        try:
            numero = int(p)
            lista.append(numero)
        except ValueError:
            print(f"'{p}' não é um número válido e foi pulado.")
alvo = int(input("Digite o número alvo: "))
print("\n procurando se existe um subconjunto cuja soma seja exatamente igual ao valor alvo...\n")
def encontrar_valores(lista, alvo):
    # Dicionário para guardar: {soma_alcançada: [lista_de_numeros_usados]}
    # Começamos com a soma 0, que é feita de uma lista vazia []
    caminhos = {0: []}
    
    for numero in lista:
        novos_caminhos = {}
        
        # Para cada soma que já conseguimos criar até agora...
        for soma_atual, numeros_usados in caminhos.items():
            nova_soma = soma_atual + numero
            
            # Se a nova soma for menor ou igual ao alvo, guardamos o caminho
            if nova_soma <= alvo:
                # O novo caminho é o que já tínhamos + o número que estamos vendo agora
                novos_caminhos[nova_soma] = numeros_usados + [numero]
        
        # Atualizamos nosso dicionário principal com as novas somas descobertas
        caminhos.update(novos_caminhos)
        
        # Se o alvo já apareceu no nosso "mapa" de somas, podemos parar e retornar!
        if alvo in caminhos:
            return tuple(caminhos[alvo]) # Retorna como tupla para manter o padrão
            
    return None

print(encontrar_valores(lista, alvo))