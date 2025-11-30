# Multiplication of a numpy matrix by its inverse in Rust.

In this example, a python operation is sped up by coding in the Rust language. The operation is multiplying a matrix of <code>float32</code> by its inverse: <code>M-> M * M.T</code> .

As the testing script <code>test_lib.py</code> shows, a speedup with a factor of at least 1.6 is reliably achieved for the size 1000x10 (a tall matrix).

<b>Usage</b>

For calling this library from python, one needs to have Rustup installed and to run a virtual environment with libraries <code>numpy, maturin</code> (see the file <code>environment.yaml</code> for the exact versions used for testing, note that newer versions of python libraries may affect the outcome of the speed test).

Compile the library in release mode by running the following command in the root folder:
```(shell)
maturin develop --release
```

This should add the library <code>mat_times_transpose_v1</code> with a single function <code>mat_times_trans</code> to the environment . Examples of usage are located in the script <code>test_lib.py</code> .

<b>Limitation</b>

This version does not scale well to large matrices. A test showed that it can be slower than the transposition-multiplication in numpy.

All suggestions and questions should be adressed to its author Alexandre Aksenov:
* GitHub: Alexandre-aksenov
* Email: alexander1aksenov@gmail.com
