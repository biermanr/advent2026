use std::path::Path;

fn calculate_distance(program: &str) -> u32 {
    let ORDER = "roygbv"; // TODO: Make static global variable
    let mut distance = 0;
    let mut prev_waypoint_index = 0;

    for current_waypoint in program.chars() {
        if let Some(current_waypoint_index) = ORDER.chars().position(|c| c == current_waypoint) {

            if current_waypoint_index == prev_waypoint_index {
                distance += ORDER.len();
            } else if current_waypoint_index > prev_waypoint_index {
                distance += current_waypoint_index - prev_waypoint_index;
            } else {
                distance += ORDER.len() + current_waypoint_index - prev_waypoint_index;
            }

            prev_waypoint_index = current_waypoint_index;
        }
    }

    distance.try_into().unwrap() // TODO: all the indices are usize, this is needed for u32 conversion. Better approach?
}

pub fn part1(data_path: &Path) -> Result<u32, std::io::Error> {
    let program = std::fs::read_to_string(data_path)?;
    Ok(calculate_distance(&program))
}

pub fn part2(data_path: &Path) -> Result<u32, std::io::Error> {
    let program = std::fs::read_to_string(data_path)?;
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

    /*
    // TODO: Make the test function take the test string as input
    #[test]
    fn test_part2() {
        let (_d, _f, test_path) = create_test_file();
        let result = part2(&test_path).expect("Error reading test file");
        assert_eq!(result, 16);
    }
    */
}
