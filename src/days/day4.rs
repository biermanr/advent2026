use std::path::Path;

fn helper(barcode: &str, k: usize) -> bool {
    let mut kmer = vec!['?'; k];

    // Step through the starting point
    for i in (0..barcode.len()).step_by(k) {

        for j in 0..k {

            // If we've reached the end of the barcode then the kmer must be ok
            if i+j >= barcode.len() { 
                return true;
            }

            let barcode_char = barcode.chars().nth(i+j).expect("Out of bounds");

            // If the barcode has a ? then it will match the kmer
            if barcode_char == '?' { continue; }

            // If the barcode and kmer match then we're ok
            if barcode_char == kmer[j] { continue; }

            // If the kmer is ? then we can set it to the barcode
            if kmer[j] == '?' {
                kmer[j] = barcode_char;
                continue;
            }

            // Otherwise this is a mismatch
            return false;
        }
    }
    return true;
}

fn find_min_operations(barcode: &str) -> usize {

    for k in 1..barcode.len() {
        if helper(barcode, k) {
            return k;
        }
    }

    barcode.len()
}

pub fn part1(data_path: &Path) -> Result<u32, std::io::Error> {
    let barcodes = std::fs::read_to_string(data_path)?;
    let mut min_operations = 0;
    for barcode in barcodes.lines() {
        min_operations += find_min_operations(barcode);
    }
    Ok(min_operations.try_into().unwrap())
}

pub fn part2(data_path: &Path) -> Result<u32, std::io::Error> {
    let barcode = std::fs::read_to_string(data_path)?;
    let barcode = barcode.replace("\n", "");
    Ok(find_min_operations(&barcode).try_into().unwrap())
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
        let data = "rgbrgbrgbr\n?rv\no??v???y\n??bg?v??\n??b?????\n???\n";
        let (_d, _f, test_path) = create_test_file(data);
        let result = part1(&test_path).expect("Error reading test file");
        assert_eq!(result, 16);
    }

    #[test]
    fn test_part2() {
        let data = "rro??\n?g\n?g???\n??r?????\n??g?\n??\nyy?v?o\n???v\nb?g??\n?y??v?or\n????r?o\n??\n?????\n?r??v?r\n";
        let (_d, _f, test_path) = create_test_file(data);
        let result = part2(&test_path).expect("Error reading test file");
        assert_eq!(result, 16);
    }
}