# Quick Start Guide - crawlforme

Get started with crawlforme in less than 2 minutes!

## Installation

```bash
# Make the script executable
chmod +x crawlforme.py
```

That's it! No dependencies to install.

## Basic Commands

### 1. Crawl Current Directory
```bash
./crawlforme.py .
```

### 2. Crawl a Specific Directory
```bash
./crawlforme.py /path/to/your/directory
```

### 3. Generate File Organization Script
```bash
./crawlforme.py ~/Downloads --generate-script
```

This creates `organize_files.sh` which you can review and run:
```bash
cat organize_files.sh    # Review what it will do
./organize_files.sh      # Run it (moves files!)
```

### 4. Export Analysis to JSON
```bash
./crawlforme.py ~/Documents --export-json analysis.json
```

## Common Use Cases

### Organize Downloads Folder
```bash
./crawlforme.py ~/Downloads --generate-script --script-output organize_downloads.sh
```

### Analyze Project Structure
```bash
./crawlforme.py ~/projects/myapp --show-sizes
```

### Find All PDFs and Excel Files
```bash
./crawlforme.py ~/Documents --max-depth 5 > document_structure.txt
```

### Quick Stats Only
```bash
./crawlforme.py /path/to/dir --no-tree
```

## Safety Tips

⚠️ **Before running generated scripts:**
1. Always review the script first: `cat organize_files.sh`
2. Test on a copy of your data first
3. Make a backup of important files
4. The script will MOVE files, not copy them

## What Gets Detected

The tool automatically categorizes:
- 📄 **Text files**: .txt, .md, .csv, .json, .log
- 📊 **Excel files**: .xlsx, .xls, .ods
- 📑 **PDFs**: .pdf
- 🖼️ **Images**: .jpg, .png, .gif, .svg
- 📝 **Documents**: .doc, .docx, .odt
- 📦 **Archives**: .zip, .tar, .gz, .rar
- 💻 **Code files**: .py, .js, .java, .c, .cpp
- ❓ **Other**: Everything else

## Next Steps

- Read the full [README.md](README.md) for all options
- Check `--help` for all command-line arguments
- Run `./example.sh` for interactive examples

## Troubleshooting

**Problem**: Permission denied  
**Solution**: Use `chmod +x crawlforme.py` or run with `python3 crawlforme.py`

**Problem**: Script not found  
**Solution**: Make sure you're in the correct directory or use the full path

**Problem**: Too much output  
**Solution**: Use `--max-depth 2` to limit crawl depth

## Support

For issues or questions, check the full documentation in [README.md](README.md).

---

**Happy organizing! 🚀**

