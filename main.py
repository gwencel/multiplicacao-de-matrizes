#funcao que vai ler o arquivo de texto
def ler_matriz_arquivo(nome_arquivo):
    matriz = []
    with open(nome_arquivo, 'r') as arquivo:
        for linha in arquivo:
            valores = list(map(int, linha.strip().split()))
            matriz.append(valores)
    return matriz

#funcao que vai verificar se a matriz é quadrada
def eh_quadrada(matriz):
    return all(len(linha) == len(matriz) for linha in matriz)

#funcao de soma
def soma(a, b):
    return a + b

#funcao de multiplicacao
def multiplicacao(a, b):
    return a * b

#funcao para multiplicar duas matrizes quadradas
def multiplicar_matrizes(A, B):
    n = len(A)
    resultado = [[0] * n for _ in range(n)]

    print("\nCálculo passo a passo:")
    for i in range(n):
        for j in range(n):
            total = 0
            termos = []
            for k in range(n):
                mult = multiplicacao(A[i][k], B[k][j])
                termos.append(f"{A[i][k]}*{B[k][j]}={mult}")
                total = soma(total, mult)
            resultado[i][j] = total
            print(f"C[{i}][{j}] = " + " + ".join(termos) + f" = {total}")
    return resultado

#funcao para imprimir uma matriz com nome
def imprimir_matriz(matriz, nome="Matriz"):
    print(f"\n{nome}:")
    for linha in matriz:
        print(" ".join(map(str, linha)))

#le as duas matrizes dos arquivos de texto
matriz1 = ler_matriz_arquivo("matriz1.txt")
matriz2 = ler_matriz_arquivo("matriz2.txt")

#verifica se as duas matrizes sao quadradas
if not (eh_quadrada(matriz1) and eh_quadrada(matriz2)):
    print("Erro: As matrizes devem ser quadradas e do mesmo tamanho.")
    exit()
    
#verifica se as duas matrizes sao do mesmo tamanho
if len(matriz1) != len(matriz2):
    print("Erro: As matrizes devem ter o mesmo tamanho.")
    exit()

#imprime das matrizes de entrada que vem do arquivo
imprimir_matriz(matriz1, "Matriz A")
imprimir_matriz(matriz2, "Matriz B")

#multiplica as duas matrizes
resultado = multiplicar_matrizes(matriz1, matriz2)

#imprime a matriz e seu resultado   
imprimir_matriz(resultado, "Matriz Resultado")
