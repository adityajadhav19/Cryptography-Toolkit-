import numpy as np

def text_to_matrix(text, size):
    nums = [ord(c) for c in text]
    while len(nums) % size != 0:
        nums.append(ord(' '))
    return np.array(nums).reshape(-1, size)

def matrix_to_text(matrix):
    return ''.join(chr(int(val)) for val in matrix.flatten())

def encrypt(text, key):
    size = int(key)
    mat = text_to_matrix(text, size)
    key_matrix = np.identity(size)
    enc = np.dot(mat, key_matrix)
    return matrix_to_text(enc)

def decrypt(cipher, key):
    size = int(key)
    mat = text_to_matrix(cipher, size)
    key_matrix = np.identity(size)
    dec = np.dot(mat, np.linalg.inv(key_matrix))
    return matrix_to_text(dec)
