from PIL import Image
import numpy as np

def load_image(path, size=(128, 128)):
    img = Image.open(path).resize(size)
    img = img.convert("L")
    return img

def to_binary_matrix(img, threshold=128):
    arr = np.array(img)
    matrix = (arr > threshold).astype(int)
    return matrix

def corrupt_matrix(matrix, percent=0.3):
    corrupted = matrix.copy()
    h, w = corrupted.shape
    count = int(h * w * percent)
    for _ in range(count):
        y = np.random.randint(0, h)
        x = np.random.randint(0, w)
        corrupted[y][x] = 0
    return corrupted

def neighbors(matrix, y, x):
    h, w = matrix.shape
    result = []
    for dy in (-1, 0, 1):
        for dx in (-1, 0, 1):
            ny = y + dy
            nx = x + dx
            if 0 <= ny < h and 0 <= nx < w:
                if dy != 0 or dx != 0:
                    result.append(matrix[ny][nx])
    return result

def restore(matrix, iterations=5):
    result = matrix.copy()
    h, w = result.shape

    for _ in range(iterations):
        new = result.copy()
        for y in range(h):
            for x in range(w):
                if result[y][x] == 0:
                    n = neighbors(result, y, x)
                    if sum(n) > len(n) // 2:
                        new[y][x] = 1
        result = new

    return result

def save_matrix(matrix, path):
    img = (matrix * 255).astype(np.uint8)
    Image.fromarray(img).save(path)

img = load_image("input.jpg")
original = to_binary_matrix(img)
broken = corrupt_matrix(original, 0.35)
restored = restore(broken, 6)

save_matrix(original, "original.png")
save_matrix(broken, "broken.png")
save_matrix(restored, "restored.png")

