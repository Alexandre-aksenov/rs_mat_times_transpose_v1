# Test the rust library

import mat_times_transpose_v1 as lib

import numpy as np
import time


# Test correctness
def test_mat2x2():
    mat = np.array([[1, 2], [3, 4]], dtype=np.float32)
    trans = mat.T
    res_numpy = np.dot(mat, trans)

    res = lib.mat_times_trans(mat)
    assert np.allclose(res, res_numpy)


def test_mat4x3():
    mat = np.arange(12, dtype=np.float32).reshape(4, 3)
    trans = mat.T
    res_numpy = np.dot(mat, trans)

    res = lib.mat_times_trans(mat)
    assert np.allclose(res, res_numpy)


# Test speed for a matrix of size 1000 x 10
def test_speed():
    rng1 = np.random.default_rng(42)
    tall_matrix = rng1.random((1000, 10), dtype=np.float32)

    start = time.time()
    res_numpy = np.dot(tall_matrix, tall_matrix.T)
    done = time.time()
    elapsed_np = done - start
    print(f"Numpy took {elapsed_np:.4f} seconds.")

    start = time.time()
    res = lib.mat_times_trans(tall_matrix)
    done = time.time()
    elapsed_lib = done - start
    print(f"Library took {elapsed_lib:.4f} seconds.")

    assert np.allclose(res, res_numpy)

    # assert acceleration by a factor of > 1.6
    assert elapsed_lib < elapsed_np / 1.6
