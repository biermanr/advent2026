use std::path::Path;
use std::collections::HashMap;

fn count_items(item_id_list: &str) -> Vec<(&str, i32)> {
    let mut item_id_counts = HashMap::new();
    for line in item_id_list.lines() {
        *item_id_counts.entry(line).or_insert(0) += 1;
    }

    item_id_counts.into_iter().collect()
}

pub fn part1(data_path: &Path) -> u32 {
    let item_id_list = std::fs::read_to_string(data_path).unwrap();
    let mut item_id_counts = count_items(&item_id_list);
    item_id_counts.sort_by_key(|v| -v.1);
    item_id_counts.iter().map(|v| v.0.parse::<u32>().unwrap()).take(3).product()
}

pub fn part2(data_path: &Path) -> u32 {
    let item_id_list = std::fs::read_to_string(data_path).unwrap();
    let mut item_id_counts = count_items(&item_id_list);
    item_id_counts.sort_by_key(|v| v.1);
    item_id_counts.iter().map(|v| v.0.parse::<u32>().unwrap()).take(3).product()
}

// Test the run function
#[cfg(test)]
mod tests {
    use super::*;
    use std::fs::File;
    use std::io::Write;
    use std::path::PathBuf;
    use tempfile::tempdir;

    fn create_test_file() -> (tempfile::TempDir, File, PathBuf) {
        let test_input = "\
57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76";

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
        let result = part1(&test_path);
        assert_eq!(result, 186276);
    }

    #[test]
    fn test_part2() {
        let (_d, _f, test_path) = create_test_file();
        let result = part2(&test_path);
        assert_eq!(result, 193050);
    }
}
