# src/Models/encryption.py
# Módulo de álgebra lineal para cifrar tableros en Batalla Naval

def multiply_matrices(A, B):
    """Multiplica dos matrices A y B (listas de listas)."""
    result = [[0 for _ in range(len(B[0]))] for _ in range(len(A))]
    for i in range(len(A)):
        for j in range(len(B[0])):
            for k in range(len(B)):
                result[i][j] += A[i][k] * B[k][j]
    return result

def matrix_inverse_2x2(K):
    """Calcula la inversa de una matriz 2x2."""
    det = K[0][0]*K[1][1] - K[0][1]*K[1][0]
    if det == 0:
        raise ValueError("La matriz clave no es invertible")
    inv_det = 1 / det
    return [
        [ K[1][1] * inv_det, -K[0][1] * inv_det],
        [-K[1][0] * inv_det,  K[0][0] * inv_det]
    ]

def encrypt_board(board, K):
    """Cifra una matriz de tablero (10x10) en bloques 2x2 usando la matriz clave K."""
    cipher = []
    for i in range(0, len(board), 2):
        row = []
        for j in range(0, len(board[0]), 2):
            block = [
                [board[i][j], board[i][j+1] if j+1 < len(board[0]) else 0],
                [board[i+1][j] if i+1 < len(board) else 0, board[i+1][j+1] if (i+1 < len(board) and j+1 < len(board[0])) else 0]
            ]
            product = multiply_matrices(K, block)
            row.append(product)
        cipher.append(row)
    return cipher

def decrypt_board(cipher, K_inv):
    """Descifra la matriz cifrada usando la inversa de la matriz clave."""
    plain = []
    for row in cipher:
        row_plain = []
        for block in row:
            decrypted_block = multiply_matrices(K_inv, block)
            row_plain.append(decrypted_block)
        plain.append(row_plain)
    return plain
