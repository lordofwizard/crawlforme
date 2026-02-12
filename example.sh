#!/bin/bash
# Example usage script for crawlforme

echo "=================================="
echo "crawlforme - Example Usage"
echo "=================================="
echo ""

# Make sure the script is executable
chmod +x crawlforme.py

echo "Example 1: Crawl current directory"
echo "Command: ./crawlforme.py ."
echo ""
./crawlforme.py .

echo ""
echo "=================================="
echo ""

echo "Example 2: Generate organization script"
echo "Command: ./crawlforme.py . --generate-script --script-output example_organize.sh"
echo ""
./crawlforme.py . --generate-script --script-output example_organize.sh

echo ""
echo "Script generated! You can review it:"
echo "  cat example_organize.sh"
echo ""
echo "And run it (CAREFUL - this will move files!):"
echo "  ./example_organize.sh"
echo ""

echo "Example 3: Export to JSON"
echo "Command: ./crawlforme.py . --export-json example_results.json --no-tree"
echo ""
./crawlforme.py . --export-json example_results.json --no-tree

echo ""
echo "=================================="
echo "All examples completed!"
echo "=================================="

