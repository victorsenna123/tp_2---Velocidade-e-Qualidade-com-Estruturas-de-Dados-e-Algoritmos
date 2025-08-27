def soma_louca(array):
    for i in range(len(array)):
        if i % 2 == 0:  # apenas índices pares
            for num in array:
                print(array[i] + num)


if __name__ == "__main__":
    exemplo = [1, 2, 3]

    print("Executando soma_louca:")
    soma_louca(exemplo)

    # --- ANÁLISE DE COMPLEXIDADE ---
    """
    A função possui dois loops aninhados:
      - Loop externo percorre todos os índices (N vezes).
      - Para metade deles (aprox. N/2, os pares), executa o loop interno (N vezes).
    
    Total de operações ~ (N/2) * N = N^2 / 2.
    Em notação Big O: O(N^2).

    Melhor caso: O(N^2) (não há saída antecipada).
    Pior caso: O(N^2).
    Espaço extra: O(1), só variáveis auxiliares.
    """

    # --- SOBRE OTIMIZAÇÃO ---
    """
    Ordem de complexidade:
      - Não é possível reduzir a complexidade para menos que O(N^2),
        porque para cada índice par (N/2 vezes), a função precisa
        somar com todos os elementos do array (N vezes).
    
    Quantidade de passos:
      - Podemos otimizar ligeiramente pré-computando algo:
        Exemplo: usar "array[i] + num" direto já é O(1), não há repetição inútil.
      - Outra micro-otimização seria evitar recomputar "array[i]" a cada soma:
            valor = array[i]
            for num in array:
                print(valor + num)
        → Isso reduz acessos à lista, mas não muda a ordem de complexidade.

    Conclusão:
      - Complexidade assintótica mínima é O(N^2).
      - Dá para reduzir apenas a sobrecarga (menos acessos e menos variáveis),
        mas não mudar a ordem geral.
    """
