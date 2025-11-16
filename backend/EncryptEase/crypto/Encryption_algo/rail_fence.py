def encrypt(text, key):
    rail = ['' for _ in range(int(key))]
    direction = None
    row = 0
    for char in text:
        rail[row] += char
        if row == 0:
            direction = 1
        elif row == int(key) - 1:
            direction = -1
        row += direction
    return ''.join(rail)

def decrypt(cipher, key):
    key = int(key)
    pattern = [['\n' for _ in range(len(cipher))] for _ in range(key)]
    dir_down = None
    row, col = 0, 0
    for i in range(len(cipher)):
        if row == 0:
            dir_down = True
        if row == key - 1:
            dir_down = False
        pattern[row][col] = '*'
        col += 1
        row += 1 if dir_down else -1
    index = 0
    for i in range(key):
        for j in range(len(cipher)):
            if pattern[i][j] == '*' and index < len(cipher):
                pattern[i][j] = cipher[index]
                index += 1
    result = []
    row, col = 0, 0
    for i in range(len(cipher)):
        if row == 0:
            dir_down = True
        if row == key - 1:
            dir_down = False
        if pattern[row][col] != '\n':
            result.append(pattern[row][col])
            col += 1
        row += 1 if dir_down else -1
    return "".join(result)
