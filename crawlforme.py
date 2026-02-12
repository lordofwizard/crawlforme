#!/usr/bin/env python3
"""
crawlforme - A file crawling utility that scans directories, identifies file types,
generates tree structures, and creates bash scripts for file organization.
"""

import argparse
import os
import sys
from pathlib import Path
from typing import Dict, List, Set
import mimetypes
import json


class FileInfo:
    """Represents information about a file."""
    
    def __init__(self, path: Path):
        self.path = path
        self.name = path.name
        self.size = path.stat().st_size if path.exists() else 0
        self.extension = path.suffix.lower()
        self.mime_type = self._detect_mime_type()
        self.category = self._categorize_file()
    
    def _detect_mime_type(self) -> str:
        """Detect the MIME type of the file."""
        mime_type, _ = mimetypes.guess_type(str(self.path))
        return mime_type or 'application/octet-stream'
    
    def _categorize_file(self) -> str:
        """Categorize file based on type."""
        # Text files
        text_extensions = {'.txt', '.md', '.csv', '.json', '.xml', '.log', '.yaml', '.yml'}
        # Excel files
        excel_extensions = {'.xls', '.xlsx', '.xlsm', '.xlsb', '.ods'}
        # PDF files
        pdf_extensions = {'.pdf'}
        # Images
        image_extensions = {'.jpg', '.jpeg', '.png', '.gif', '.bmp', '.svg', '.webp'}
        # Documents
        doc_extensions = {'.doc', '.docx', '.odt', '.rtf'}
        # Archives
        archive_extensions = {'.zip', '.tar', '.gz', '.rar', '.7z', '.bz2'}
        # Code files
        code_extensions = {'.py', '.js', '.java', '.c', '.cpp', '.h', '.hpp', '.rs', '.go', '.rb', '.php'}
        
        if self.extension in text_extensions:
            return 'text'
        elif self.extension in excel_extensions:
            return 'excel'
        elif self.extension in pdf_extensions:
            return 'pdf'
        elif self.extension in image_extensions:
            return 'image'
        elif self.extension in doc_extensions:
            return 'document'
        elif self.extension in archive_extensions:
            return 'archive'
        elif self.extension in code_extensions:
            return 'code'
        elif 'text' in self.mime_type:
            return 'text'
        else:
            return 'other'
    
    def to_dict(self) -> Dict:
        """Convert FileInfo to dictionary."""
        return {
            'path': str(self.path),
            'name': self.name,
            'size': self.size,
            'extension': self.extension,
            'mime_type': self.mime_type,
            'category': self.category
        }


class FileCrawler:
    """Main crawler class for scanning directories."""
    
    def __init__(self, root_path: Path, max_depth: int = None):
        self.root_path = root_path
        self.max_depth = max_depth
        self.files: List[FileInfo] = []
        self.directories: List[Path] = []
        self.stats: Dict[str, int] = {
            'total_files': 0,
            'total_dirs': 0,
            'total_size': 0
        }
        self.category_stats: Dict[str, int] = {}
    
    def crawl(self) -> None:
        """Crawl the directory tree."""
        print(f"Crawling: {self.root_path}")
        self._crawl_recursive(self.root_path, 0)
        self._calculate_stats()
    
    def _crawl_recursive(self, current_path: Path, depth: int) -> None:
        """Recursively crawl directories."""
        if self.max_depth is not None and depth > self.max_depth:
            return
        
        try:
            for item in current_path.iterdir():
                if item.is_file():
                    file_info = FileInfo(item)
                    self.files.append(file_info)
                elif item.is_dir():
                    self.directories.append(item)
                    self._crawl_recursive(item, depth + 1)
        except PermissionError:
            print(f"Permission denied: {current_path}", file=sys.stderr)
        except Exception as e:
            print(f"Error accessing {current_path}: {e}", file=sys.stderr)
    
    def _calculate_stats(self) -> None:
        """Calculate statistics from crawled files."""
        self.stats['total_files'] = len(self.files)
        self.stats['total_dirs'] = len(self.directories)
        self.stats['total_size'] = sum(f.size for f in self.files)
        
        # Category statistics
        for file_info in self.files:
            category = file_info.category
            self.category_stats[category] = self.category_stats.get(category, 0) + 1
    
    def generate_tree(self, show_files: bool = True, show_sizes: bool = False) -> str:
        """Generate a tree structure representation."""
        tree_lines = [f"{self.root_path}/"]
        
        # Build directory tree structure
        dir_tree = self._build_tree_structure()
        self._generate_tree_lines(dir_tree, "", tree_lines, show_files, show_sizes)
        
        return "\n".join(tree_lines)
    
    def _build_tree_structure(self) -> Dict:
        """Build a hierarchical tree structure."""
        tree = {}
        
        # Add all directories
        for directory in sorted(self.directories):
            rel_path = directory.relative_to(self.root_path)
            parts = rel_path.parts
            current = tree
            for part in parts:
                if part not in current:
                    current[part] = {'dirs': {}, 'files': []}
                current = current[part]['dirs']
        
        # Add all files
        for file_info in sorted(self.files, key=lambda x: x.path):
            rel_path = file_info.path.relative_to(self.root_path)
            parts = rel_path.parts
            
            if len(parts) == 1:
                # File in root directory
                if '__root_files__' not in tree:
                    tree['__root_files__'] = {'dirs': {}, 'files': []}
                tree['__root_files__']['files'].append(file_info)
            else:
                # Navigate to the parent directory
                current = tree
                for part in parts[:-1]:
                    if part in current:
                        current = current[part]['dirs']
                    else:
                        # Directory not in tree, create it
                        current[part] = {'dirs': {}, 'files': []}
                        current = current[part]['dirs']
                
                # Find the parent directory entry
                parent_key = parts[-2] if len(parts) > 1 else '__root_files__'
                # Add file to parent directory
                if parts[-2] in tree:
                    current_search = tree
                    for part in parts[:-1]:
                        if part in current_search:
                            current_search = current_search[part]
                            break
                        current_search = current_search.get(part, {}).get('dirs', {})
                    if 'files' not in current_search:
                        current_search['files'] = []
                    current_search['files'].append(file_info)
        
        return tree
    
    def _generate_tree_lines(self, tree: Dict, prefix: str, lines: List[str], 
                            show_files: bool, show_sizes: bool, is_last: bool = True) -> None:
        """Generate tree lines recursively."""
        items = [(k, v) for k, v in tree.items() if k != '__root_files__']
        
        # Handle root files
        if '__root_files__' in tree and show_files:
            for i, file_info in enumerate(tree['__root_files__']['files']):
                is_last_file = (i == len(tree['__root_files__']['files']) - 1) and len(items) == 0
                connector = "└── " if is_last_file else "├── "
                size_str = f" ({self._format_size(file_info.size)})" if show_sizes else ""
                category_str = f" [{file_info.category}]"
                lines.append(f"{prefix}{connector}{file_info.name}{size_str}{category_str}")
        
        # Process directories
        for idx, (name, content) in enumerate(items):
            is_last_item = (idx == len(items) - 1)
            connector = "└── " if is_last_item else "├── "
            lines.append(f"{prefix}{connector}{name}/")
            
            extension = "    " if is_last_item else "│   "
            new_prefix = prefix + extension
            
            # Add files in this directory
            if show_files and 'files' in content:
                files = content['files']
                has_subdirs = bool(content.get('dirs', {}))
                
                for file_idx, file_info in enumerate(files):
                    is_last_file = (file_idx == len(files) - 1) and not has_subdirs
                    file_connector = "└── " if is_last_file else "├── "
                    size_str = f" ({self._format_size(file_info.size)})" if show_sizes else ""
                    category_str = f" [{file_info.category}]"
                    lines.append(f"{new_prefix}{file_connector}{file_info.name}{size_str}{category_str}")
            
            # Recurse into subdirectories
            if 'dirs' in content and content['dirs']:
                self._generate_tree_lines(content['dirs'], new_prefix, lines, show_files, show_sizes, is_last_item)
    
    def _format_size(self, size: int) -> str:
        """Format file size in human-readable format."""
        for unit in ['B', 'KB', 'MB', 'GB', 'TB']:
            if size < 1024.0:
                return f"{size:.1f}{unit}"
            size /= 1024.0
        return f"{size:.1f}PB"
    
    def generate_organize_script(self, output_dir: Path = None) -> str:
        """Generate a bash script to organize files by category."""
        if output_dir is None:
            output_dir = self.root_path / "organized"
        
        script_lines = [
            "#!/bin/bash",
            "# Auto-generated file organization script by crawlforme",
            f"# Source directory: {self.root_path}",
            f"# Target directory: {output_dir}",
            "",
            "set -e  # Exit on error",
            "",
            "# Create target directories",
        ]
        
        # Create directories for each category
        categories = set(f.category for f in self.files)
        for category in sorted(categories):
            script_lines.append(f'mkdir -p "{output_dir}/{category}"')
        
        script_lines.append("")
        script_lines.append("# Move files to their respective categories")
        script_lines.append("")
        
        # Group files by category
        files_by_category: Dict[str, List[FileInfo]] = {}
        for file_info in self.files:
            category = file_info.category
            if category not in files_by_category:
                files_by_category[category] = []
            files_by_category[category].append(file_info)
        
        # Generate mv commands
        for category in sorted(files_by_category.keys()):
            script_lines.append(f"# Moving {category} files")
            for file_info in files_by_category[category]:
                src = file_info.path
                dst = output_dir / category / file_info.name
                script_lines.append(f'mv "{src}" "{dst}"')
            script_lines.append("")
        
        script_lines.append('echo "File organization complete!"')
        
        return "\n".join(script_lines)
    
    def print_stats(self) -> None:
        """Print statistics about crawled files."""
        print("\n" + "=" * 60)
        print("CRAWL STATISTICS")
        print("=" * 60)
        print(f"Total Files: {self.stats['total_files']}")
        print(f"Total Directories: {self.stats['total_dirs']}")
        print(f"Total Size: {self._format_size(self.stats['total_size'])}")
        print("\nFiles by Category:")
        for category, count in sorted(self.category_stats.items()):
            print(f"  {category:15s}: {count:5d} files")
        print("=" * 60)
    
    def export_json(self, output_path: Path) -> None:
        """Export crawl results to JSON."""
        data = {
            'root_path': str(self.root_path),
            'stats': self.stats,
            'category_stats': self.category_stats,
            'files': [f.to_dict() for f in self.files],
            'directories': [str(d) for d in self.directories]
        }
        
        with open(output_path, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
        
        print(f"Results exported to: {output_path}")


def main():
    """Main entry point for the application."""
    parser = argparse.ArgumentParser(
        description='crawlforme - Crawl directories, identify file types, and generate organization scripts',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Crawl current directory
  crawlforme.py .

  # Crawl with maximum depth of 3 levels
  crawlforme.py /path/to/dir --max-depth 3

  # Generate organization script
  crawlforme.py /path/to/dir --generate-script --script-output organize.sh

  # Export results to JSON
  crawlforme.py /path/to/dir --export-json results.json

  # Show detailed tree with file sizes
  crawlforme.py /path/to/dir --show-sizes

  # Only show directory tree (no files)
  crawlforme.py /path/to/dir --dirs-only
        """
    )
    
    parser.add_argument(
        'path',
        type=str,
        nargs='?',
        default='.',
        help='Path to crawl (default: current directory)'
    )
    
    parser.add_argument(
        '--max-depth',
        type=int,
        default=None,
        help='Maximum depth to crawl (default: unlimited)'
    )
    
    parser.add_argument(
        '--show-sizes',
        action='store_true',
        help='Show file sizes in tree output'
    )
    
    parser.add_argument(
        '--dirs-only',
        action='store_true',
        help='Show only directories in tree (no files)'
    )
    
    parser.add_argument(
        '--generate-script',
        action='store_true',
        help='Generate bash script to organize files'
    )
    
    parser.add_argument(
        '--script-output',
        type=str,
        default='organize_files.sh',
        help='Output filename for generated script (default: organize_files.sh)'
    )
    
    parser.add_argument(
        '--organize-dir',
        type=str,
        default=None,
        help='Target directory for file organization (default: ./organized)'
    )
    
    parser.add_argument(
        '--export-json',
        type=str,
        default=None,
        help='Export results to JSON file'
    )
    
    parser.add_argument(
        '--no-tree',
        action='store_true',
        help='Do not display tree output'
    )
    
    parser.add_argument(
        '--no-stats',
        action='store_true',
        help='Do not display statistics'
    )
    
    args = parser.parse_args()
    
    # Validate and resolve path
    target_path = Path(args.path).resolve()
    
    if not target_path.exists():
        print(f"Error: Path does not exist: {target_path}", file=sys.stderr)
        sys.exit(1)
    
    if not target_path.is_dir():
        print(f"Error: Path is not a directory: {target_path}", file=sys.stderr)
        sys.exit(1)
    
    # Create crawler and crawl
    crawler = FileCrawler(target_path, max_depth=args.max_depth)
    crawler.crawl()
    
    # Display statistics
    if not args.no_stats:
        crawler.print_stats()
    
    # Display tree
    if not args.no_tree:
        print("\n" + "=" * 60)
        print("DIRECTORY TREE")
        print("=" * 60)
        tree = crawler.generate_tree(
            show_files=not args.dirs_only,
            show_sizes=args.show_sizes
        )
        print(tree)
        print("=" * 60)
    
    # Generate organization script
    if args.generate_script:
        organize_dir = Path(args.organize_dir) if args.organize_dir else target_path / "organized"
        script_content = crawler.generate_organize_script(organize_dir)
        
        script_path = Path(args.script_output)
        with open(script_path, 'w', encoding='utf-8') as f:
            f.write(script_content)
        
        # Make script executable
        os.chmod(script_path, 0o755)
        
        print(f"\nOrganization script generated: {script_path}")
        print(f"Run it with: ./{script_path}")
    
    # Export to JSON
    if args.export_json:
        export_path = Path(args.export_json)
        crawler.export_json(export_path)


if __name__ == '__main__':
    main()

