#!/usr/bin/env bash

# Setup Script for Python Data Science & AI/ML Learning Project
# This script sets up the project environment for development

set -e  # Exit on error

echo "======================================================================"
echo "Python Data Science & AI/ML Learning Project - Setup"
echo "======================================================================"

# Colors for output
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

PROJECT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

echo -e "${BLUE}Project Directory: ${PROJECT_DIR}${NC}"

# Check Python version
echo -e "\n${YELLOW}Checking Python version...${NC}"
python_version=$(python3 -c 'import sys; print(".".join(map(str, sys.version_info[:2])))')
python_major=$(echo $python_version | cut -d. -f1)
python_minor=$(echo $python_version | cut -d. -f2)

if [ "$python_major" -lt 3 ] || ([ "$python_major" -eq 3 ] && [ "$python_minor" -lt 9 ]); then
    echo -e "${RED}Error: Python 3.9+ required. Found $python_version${NC}"
    exit 1
fi
echo -e "${GREEN}✓ Python $python_version found${NC}"

# Create virtual environment
echo -e "\n${YELLOW}Creating virtual environment...${NC}"
if [ ! -d "$PROJECT_DIR/venv" ]; then
    python3 -m venv "$PROJECT_DIR/venv"
    echo -e "${GREEN}✓ Virtual environment created${NC}"
else
    echo -e "${GREEN}✓ Virtual environment already exists${NC}"
fi

# Activate virtual environment
echo -e "\n${YELLOW}Activating virtual environment...${NC}"
source "$PROJECT_DIR/venv/bin/activate"
echo -e "${GREEN}✓ Virtual environment activated${NC}"

# Upgrade pip
echo -e "\n${YELLOW}Upgrading pip...${NC}"
pip install --upgrade pip setuptools wheel > /dev/null 2>&1
echo -e "${GREEN}✓ pip upgraded${NC}"

# Install dependencies
echo -e "\n${YELLOW}Installing dependencies...${NC}"
pip install -e "$PROJECT_DIR[dev]" > /dev/null 2>&1
echo -e "${GREEN}✓ Dependencies installed${NC}"

# Verify installation
echo -e "\n${YELLOW}Verifying installation...${NC}"
python3 -c "import python_learning; print('✓ python_learning package imported successfully')"

# Summary
echo -e "\n${GREEN}======================================================================"
echo "Setup Complete!"
echo "======================================================================${NC}"
echo -e "\n${BLUE}Next Steps:${NC}"
echo "1. Activate the virtual environment:"
echo "   source venv/bin/activate"
echo ""
echo "2. Run examples:"
echo "   python3 src/python_learning/fundamentals/variables_and_types.py"
echo ""
echo "3. Run all examples:"
echo "   python3 run_examples.py"
echo ""
echo "4. Run tests:"
echo "   pytest -v"
echo ""
echo "5. Push to GitHub:"
echo "   git remote add origin https://github.com/yourusername/python-ds-ai-ml.git"
echo "   git branch -M main"
echo "   git push -u origin main"
echo ""
