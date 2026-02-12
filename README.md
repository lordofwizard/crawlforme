# crawlforme

A powerful Python utility for crawling directories, identifying file types, generating tree structures, and creating bash scripts for file organization.

## Features

- 🔍 **Recursive Directory Crawling**: Scan directories at any depth
- 📁 **File Type Detection**: Automatically categorizes files (text, excel, PDF, images, documents, code, archives, etc.)
- 🌳 **Tree Structure Generation**: Beautiful ASCII tree visualization of your directory structure
- 📊 **Statistics**: Detailed statistics about files, directories, and sizes
- 🔧 **Bash Script Generation**: Automatically creates scripts to organize files by category
- 💾 **JSON Export**: Export crawl results for further processing
- 🎨 **Customizable Output**: Control depth, visibility, and detail level

## Installation

No external dependencies required! Uses only Python standard library.

### Prerequisites

- Python 3.6 or higher

### Setup

1. Clone or download the script:
```bash
git clone <repository-url>
cd lokesha_file
```

2. Make the script executable:
```bash
chmod +x crawlforme.py
```

## Usage

### Basic Usage

Crawl the current directory:
```bash
./crawlforme.py .
```

Crawl a specific directory:
```bash
./crawlforme.py /path/to/directory
```

### Advanced Options

#### Limit Crawl Depth
```bash
./crawlforme.py /path/to/dir --max-depth 3
```

#### Show File Sizes
```bash
./crawlforme.py /path/to/dir --show-sizes
```

#### Show Only Directories
```bash
./crawlforme.py /path/to/dir --dirs-only
```

#### Generate Organization Script
```bash
./crawlforme.py /path/to/dir --generate-script --script-output organize.sh
```

This creates a bash script that will organize all files into subdirectories based on their category (text, excel, pdf, image, etc.).

#### Specify Organization Directory
```bash
./crawlforme.py /path/to/dir --generate-script --organize-dir /path/to/organized
```

#### Export Results to JSON
```bash
./crawlforme.py /path/to/dir --export-json results.json
```

#### Hide Statistics or Tree
```bash
./crawlforme.py /path/to/dir --no-stats
./crawlforme.py /path/to/dir --no-tree
```

### Complete Example

```bash
# Crawl Documents folder, show sizes, generate organization script
./crawlforme.py ~/Documents --max-depth 5 --show-sizes --generate-script --script-output organize_docs.sh --export-json docs_analysis.json
```

## Command-Line Arguments

| Argument | Description | Default |
|----------|-------------|---------|
| `path` | Path to crawl | `.` (current directory) |
| `--max-depth N` | Maximum depth to crawl | Unlimited |
| `--show-sizes` | Show file sizes in tree output | False |
| `--dirs-only` | Show only directories (no files) | False |
| `--generate-script` | Generate bash organization script | False |
| `--script-output FILE` | Output filename for script | `organize_files.sh` |
| `--organize-dir DIR` | Target directory for organization | `./organized` |
| `--export-json FILE` | Export results to JSON | None |
| `--no-tree` | Do not display tree output | False |
| `--no-stats` | Do not display statistics | False |

## File Categories

The application categorizes files into the following types:

- **text**: `.txt`, `.md`, `.csv`, `.json`, `.xml`, `.log`, `.yaml`, `.yml`
- **excel**: `.xls`, `.xlsx`, `.xlsm`, `.xlsb`, `.ods`
- **pdf**: `.pdf`
- **image**: `.jpg`, `.jpeg`, `.png`, `.gif`, `.bmp`, `.svg`, `.webp`
- **document**: `.doc`, `.docx`, `.odt`, `.rtf`
- **archive**: `.zip`, `.tar`, `.gz`, `.rar`, `.7z`, `.bz2`
- **code**: `.py`, `.js`, `.java`, `.c`, `.cpp`, `.h`, `.hpp`, `.rs`, `.go`, `.rb`, `.php`
- **other**: Everything else

## Output Examples

### Tree Output
```
/home/user/documents/
├── reports/
│   ├── 2023-report.pdf [pdf]
│   └── data.xlsx [excel]
├── notes.txt [text]
└── image.png [image]
```

### Statistics Output
```
============================================================
CRAWL STATISTICS
============================================================
Total Files: 42
Total Directories: 8
Total Size: 15.3MB

Files by Category:
  text           :    12 files
  pdf            :     8 files
  excel          :     5 files
  image          :    10 files
  document       :     4 files
  code           :     3 files
============================================================
```

### Generated Bash Script
```bash
#!/bin/bash
# Auto-generated file organization script by crawlforme

set -e  # Exit on error

# Create target directories
mkdir -p "organized/text"
mkdir -p "organized/pdf"
mkdir -p "organized/excel"

# Move files to their respective categories
# Moving text files
mv "notes.txt" "organized/text/notes.txt"
...

echo "File organization complete!"
```

## OCR Integration (Coming Soon)

The application is designed with OCR integration in mind. Future versions will include:
- Text extraction from PDFs
- OCR for images
- Content indexing for Excel files
- Full-text search capabilities

## Error Handling

The application handles common errors gracefully:
- **Permission Denied**: Skips directories without read permissions
- **Invalid Path**: Validates paths before crawling
- **Symlinks**: Follows symbolic links by default

## Contributing

Contributions are welcome! Please feel free to submit issues or pull requests.

## License

This project is open source and available under the MIT License.

## Author

Created for efficient file management and organization.

## Future Enhancements

- [ ] OCR text extraction for PDFs and images
- [ ] Content search and indexing
- [ ] Duplicate file detection
- [ ] File integrity checks (checksums)
- [ ] Interactive mode for file organization
- [ ] Web UI for visualization
- [ ] Database storage for large crawls
- [ ] Parallel processing for faster crawls

## Troubleshooting

### Permission Errors
If you encounter permission errors, try running with appropriate privileges or specify a different directory.

### Large Directories
For very large directories, consider using `--max-depth` to limit the crawl depth, or use `--no-tree` to skip tree visualization.

### Script Execution
If the generated bash script doesn't execute, ensure it has execute permissions:
```bash
chmod +x organize_files.sh
```

## Examples

### Example 1: Quick Audit
```bash
./crawlforme.py ~/Downloads
```

### Example 2: Organize Photos
```bash
./crawlforme.py ~/Pictures --generate-script --script-output organize_photos.sh
```

### Example 3: Deep Analysis
```bash
./crawlforme.py /var/log --max-depth 10 --export-json log_analysis.json --no-tree
```

### Example 4: Documentation Scan
```bash
./crawlforme.py ~/Documents --show-sizes --dirs-only
```

---

For more information or support, please open an issue on the project repository.

