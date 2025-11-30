use pyo3::prelude::*;

use numpy::{IntoPyArray};
use numpy;

use ndarray::{Ix2};


/// Multiply a matrix by its transpose.
#[pyfunction]
fn mat_times_trans<'py>(py: Python<'py>, py_mat: numpy::PyReadonlyArray2<f32>) -> PyResult<Bound<'py, numpy::PyArray<f32, Ix2>>> {
    // Convert numpy array to 'ndarray'
    let mat = py_mat.as_array().into_dimensionality::<Ix2>().unwrap();
    // ArrayBase<ViewRepr<&f32>, Ix2>,
    // see: https://docs.rs/ndarray/latest/ndarray/struct.ArrayBase.html
    // Possible improvement: throw exception if not a matrix

    // Operation in 'ndarray'
    let res = mat.dot(&mat.reversed_axes()); // Array2<f32>

    // Return the result to numpy,
    Ok(res.into_pyarray(py))
}

/// A Python module implemented in Rust.
#[pymodule]
fn mat_times_transpose_v1(m: &Bound<'_, PyModule>) -> PyResult<()> {
    m.add_function(wrap_pyfunction!(mat_times_trans, m)?)?;
    Ok(())
}
