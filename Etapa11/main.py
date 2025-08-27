def primeiro_duplicado(array):
    vistos = set()
    for num in array:
        if num in vistos:
            return num
        vistos.add(num)
    return None


if __name__ == "__main__":
    arr = [1, 2, 3, 4, 5, 0, 2, 4, 6, 8]
    print(f"Primeiro duplicado: {primeiro_duplicado(arr)}")  # 2

    # Complexidade: O(N), cada elemento é processado uma vez
