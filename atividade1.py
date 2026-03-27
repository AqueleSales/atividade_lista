import random

def main():
    lista = []
    print(input("Digite os conjuntos da lista (digite 'fim' para encerrar): "))
    while True:
        conjunto = input()
        if conjunto.lower() == 'fim':
            break
        lista.append(conjunto)
    
    tupla =(0, lista)
    print("Tupla:", tupla)


def mesclar(tupla, lista):
    tupla = tupla + tuple(lista)
    return tupla

main()


def mesclar_intervalos(intervalos):
    if not intervalos:
        return []
    
    # Passo 1: Ordenar é fundamental para a comparação funcionar
    intervalos.sort()
    
    resultado = [intervalos[0]]
    
    for inicio_atual, fim_atual in intervalos[1:]:
        inicio_anterior, fim_anterior = resultado[-1]
        
        # Comparação: O início do atual está "dentro" do intervalo anterior?
        if inicio_atual <= fim_anterior:
            # Se sim, "estica" o fim do anterior se o atual for maior
            novo_fim = max(fim_anterior, fim_atual)
            resultado[-1] = (inicio_anterior, novo_fim)
        else:
            # Se não, é um intervalo novo e separado
            resultado.append((inicio_atual, fim_atual))
            
    return resultado

# --- Parte onde a pessoa escreve os pares ---
lista_do_usuario = []
print("Digite os intervalos (ex: 1 4). Digite 'sair' para finalizar.")

while True:
    entrada = input("Intervalo (inicio fim): ").lower()
    if entrada == 'sair':
        break
    
    try:
        # Transforma a string "1 4" em uma tupla de inteiros (1, 4)
        partes = tuple(map(int, entrada.split()))
        if len(partes) != 2:
            print("Por favor, digite apenas dois números.")
            continue
        lista_do_usuario.append(partes)
    except ValueError:
        print("Entrada inválida! Use apenas números.")

# --- Parte onde o programa compara e mostra o resultado ---
print(f"\nSua lista original: {lista_do_usuario}")
resultado_final = mesclar_intervalos(lista_do_usuario)
print(f"Lista mesclada: {resultado_final}")

