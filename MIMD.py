# MIMD - Multiprocessing Matrix Addition
import multiprocessing

A = [[1, 2], [3, 4]]
B = [[5, 6], [7, 8]]

def compute_row(i):
    return [A[i][j] + B[i][j] for j in range(len(A[0]))]

if __name__ == "__main__":
    pool = multiprocessing.Pool(2)
    result = pool.map(compute_row, [0, 1])
    pool.close()
    pool.join()

    print("MIMD Result:", result)