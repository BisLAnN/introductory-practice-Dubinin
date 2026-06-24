
import numpy as np

def gauss_jordan(matrix):
    n = len(matrix)

    for i in range(n):
        pivot = max(range(i, n), key=lambda r: abs(matrix[r][i]))
        matrix[i], matrix[pivot] = matrix[pivot], matrix[i]

        if abs(matrix[i][i]) < 1e-9:
            raise ValueError("Система не имеет единственного решения")

        div = matrix[i][i]
        for j in range(n + 1):
            matrix[i][j] /= div

        for k in range(n):
            if k != i:
                factor = matrix[k][i]
                for j in range(n + 1):
                    matrix[k][j] -= factor * matrix[i][j]

    return [matrix[i][n] for i in range(n)]


def main():
    try:
        n = int(input("Введите количество неизвестных: "))
        if n <= 0:
            raise ValueError

        matrix = []
        print("Введите коэффициенты расширенной матрицы:")
        for i in range(n):
            row = list(map(float, input(f"Строка {i+1}: ").split()))
            if len(row) != n + 1:
                raise ValueError("Неверное количество элементов в строке")
            matrix.append(row)

        result = gauss_jordan(matrix)

        print("\nРешение системы:")
        for i, x in enumerate(result, start=1):
            print(f"x{i} = {x:.6f}")

    except Exception as e:
        print("Ошибка:", e)


if __name__ == "__main__":
    main()
