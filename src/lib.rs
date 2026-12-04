use pyo3::prelude::*;
use std::path::PathBuf;

mod days;

#[allow(clippy::needless_pass_by_value)]
#[pyfunction]
fn day1_part1(data_path: PathBuf) -> PyResult<u32> {
    Ok(days::day1::part1(&data_path)?)
}

#[allow(clippy::needless_pass_by_value)]
#[pyfunction]
fn day1_part2(data_path: PathBuf) -> PyResult<u32> {
    Ok(days::day1::part2(&data_path)?)
}

#[allow(clippy::needless_pass_by_value)]
#[pyfunction]
fn day2_part1(data_path: PathBuf) -> PyResult<u32> {
    Ok(days::day2::part1(&data_path)?)
}

#[allow(clippy::needless_pass_by_value)]
#[pyfunction]
fn day2_part2(data_path: PathBuf) -> PyResult<u32> {
    Ok(days::day2::part2(&data_path)?)
}

#[allow(clippy::needless_pass_by_value)]
#[pyfunction]
fn day4_part1(data_path: PathBuf) -> PyResult<u32> {
    Ok(days::day4::part1(&data_path)?)
}

#[allow(clippy::needless_pass_by_value)]
#[pyfunction]
fn day4_part2(data_path: PathBuf) -> PyResult<u32> {
    Ok(days::day4::part2(&data_path)?)
}

#[pymodule]
fn advent2026(m: &Bound<'_, PyModule>) -> PyResult<()> {
    m.add_function(wrap_pyfunction!(day1_part1, m)?)?;
    m.add_function(wrap_pyfunction!(day1_part2, m)?)?;
    m.add_function(wrap_pyfunction!(day2_part1, m)?)?;
    m.add_function(wrap_pyfunction!(day2_part2, m)?)?;
    m.add_function(wrap_pyfunction!(day4_part1, m)?)?;
    m.add_function(wrap_pyfunction!(day4_part2, m)?)?;
    Ok(())
}
