use std::path::Path;

fn calculate_distance(program: &str) -> u32 {
    let mut waypoints = "oygbvr".chars().cycle(); // note moved r to the back for the first iteration
    let mut distance = 0;

    for current_waypoint in program.chars() {
        distance += 1; // we always take at least one step because of next in the compare

        while Some(current_waypoint) != waypoints.next() {
            distance += 1;
        }
    }

    distance
}

pub fn part1(data_path: &Path) -> Result<u32, std::io::Error> {
    let program = std::fs::read_to_string(data_path)?;
    let program = program.trim();
    Ok(calculate_distance(&program))
}

pub fn part2(data_path: &Path) -> Result<u32, std::io::Error> {
    let program = std::fs::read_to_string(data_path)?;
    let program = program.trim();
    let optimal_waypoint_order = "rvbgyo";

    let mut program: Vec<_> = program.chars().collect();
    program.sort_by(|a,b| 
        optimal_waypoint_order.chars().position(|c| *a == c).unwrap().cmp(
            &optimal_waypoint_order.chars().position(|c| *b == c).unwrap()
        )
    );

    let program: String = program.iter().collect();

    Ok(calculate_distance(&program))
}

#[cfg(test)]
mod tests {
    use super::*;
    use std::fs::File;
    use std::io::Write;
    use std::path::PathBuf;
    use tempfile::tempdir;

    fn create_test_file(data: &str) -> (tempfile::TempDir, File, PathBuf) {
        let temp_dir = tempdir().unwrap();
        let f_path = temp_dir.path().join("test_input.txt");
        let mut temp_file = File::create(f_path.clone()).unwrap();
        write!(temp_file, "{data}").unwrap();

        // have to return dir and file so they don't go out of scope
        (temp_dir, temp_file, f_path)
    }

    #[test]
    fn test_part1() {
        let (_d, _f, test_path) = create_test_file("obbvb\n");
        let result = part1(&test_path).expect("Error reading test file");
        assert_eq!(result, 16);
    }

    #[test]
    fn test_part2() {
        let (_d, _f, test_path) = create_test_file("vrvbvg\n");
        let result = part2(&test_path).expect("Error reading test file");
        assert_eq!(result, 33);
    }
}
