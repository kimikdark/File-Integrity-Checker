# File Integrity Checker

A Python script to create and verify SHA-256 checksums for files in a directory, ensuring their integrity by detecting changes or deletions.

## Features
- **Create Baseline**: Generates a `checksums.baseline` file containing SHA-256 hashes of all files in a specified directory (excluding the baseline file itself).
- **Verify Integrity**: Compares current file hashes against the baseline to detect added, altered, or removed files.
- **Command-Line Interface**: Simple usage with `create` and `verify` commands.

## Requirements
- Python 3.6+
- Standard libraries: `hashlib`, `os`, `sys`

## Installation
1. Clone the repository:
   ```bash
   git clone https://github.com/<your-username>/file-integrity-checker.git
   ```
2. Navigate to the project directory:
   ```bash
   cd file-integrity-checker
   ```

## Usage
Run the script from the command line with the following syntax:
```bash
python3 hash_checker.py [create|verify] <directory>
```

### Commands
- **`create`**: Generates a baseline file (`checksums.baseline`) with SHA-256 hashes of all files in the specified directory.
- **`verify`**: Checks the integrity of files in the directory against the baseline, reporting any changes or missing files.

### Examples
1. Create a baseline for a directory:
   ```bash
   python3 hash_checker.py create ./my_folder
   ```
   Output: `Baseline created with X files`

2. Verify file integrity:
   ```bash
   python3 hash_checker.py verify ./my_folder
   ```
   Output:
   ```
   OK: file1.txt
   ALTERED: file2.txt
   REMOVED: file3.txt
   Summary: 2 files altered
   ```

## Notes
- The baseline file (`checksums.baseline`) is stored in the specified directory.
- Files with the `.baseline` extension are ignored during baseline creation.
- Ensure the directory path is valid and accessible.
- The script does not handle subdirectories; it only processes files directly in the specified directory.

## Contributing
Contributions are welcome! Please submit a pull request or open an issue on GitHub for suggestions or bug reports.

## License
This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.