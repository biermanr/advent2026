use std::path::Path;

pub fn part1(data_path: &Path) -> Result<u32, std::io::Error> {
    let item_id_list = std::fs::read_to_string(data_path)?;
    Ok(0)
}

pub fn part2(data_path: &Path) -> Result<u32, std::io::Error> {
    let item_id_list = std::fs::read_to_string(data_path)?;
    Ok(0)
}

#[cfg(test)]
mod tests {
    use super::*;
    use std::fs::File;
    use std::io::Write;
    use std::path::PathBuf;
    use tempfile::tempdir;

    fn create_test_file() -> (tempfile::TempDir, File, PathBuf) {
        let test_input = "obbvb\n";
        let temp_dir = tempdir().unwrap();
        let f_path = temp_dir.path().join("test_input.txt");
        let mut temp_file = File::create(f_path.clone()).unwrap();
        write!(temp_file, "{test_input}").unwrap();

        // have to return dir and file so they don't go out of scope
        (temp_dir, temp_file, f_path)
    }

    #[test]
    fn test_part1() {
        let (_d, _f, test_path) = create_test_file();
        let result = part1(&test_path).expect("Error reading test file");
        assert_eq!(result, 16);
    }
}
