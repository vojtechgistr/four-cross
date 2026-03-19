#!/bin/bash

# Connect 4 Online - Auto Installer & Launcher
# Automatically installs dependencies on any platform

set -e  # Exit on error

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Function to detect OS
detect_os() {
    if [[ "$OSTYPE" == "linux-gnu"* ]]; then
        echo "linux"
    elif [[ "$OSTYPE" == "darwin"* ]]; then
        echo "macos"
    elif [[ "$OSTYPE" == "cygwin" ]] || [[ "$OSTYPE" == "msys" ]] || [[ "$OSTYPE" == "win32" ]]; then
        echo "windows"
    else
        echo "unknown"
    fi
}

# Function to check if command exists
command_exists() {
    command -v "$1" >/dev/null 2>&1
}

# Function to install Python on different platforms
install_python() {
    local os=$(detect_os)
    echo -e "${YELLOW}📦 Installing Python...${NC}"
    
    case $os in
        "linux")
            if command_exists apt-get; then
                echo "Installing Python via apt..."
                sudo apt-get update
                sudo apt-get install -y python3 python3-pip python3-venv
            elif command_exists yum; then
                echo "Installing Python via yum..."
                sudo yum install -y python3 python3-pip
            elif command_exists dnf; then
                echo "Installing Python via dnf..."
                sudo dnf install -y python3 python3-pip
            elif command_exists pacman; then
                echo "Installing Python via pacman..."
                sudo pacman -S --noconfirm python python-pip
            else
                echo -e "${RED}❌ Unsupported Linux distribution. Please install Python 3.7+ manually.${NC}"
                exit 1
            fi
            ;;
        "macos")
            if command_exists brew; then
                echo "Installing Python via Homebrew..."
                brew install python
            else
                echo -e "${YELLOW}Installing Homebrew first...${NC}"
                /bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
                brew install python
            fi
            ;;
        "windows")
            echo -e "${RED}❌ Please install Python 3.7+ from https://python.org/downloads/${NC}"
            echo "Make sure to check 'Add Python to PATH' during installation."
            exit 1
            ;;
        *)
            echo -e "${RED}❌ Unsupported OS. Please install Python 3.7+ manually.${NC}"
            exit 1
            ;;
    esac
}

# Function to get Python command
get_python_cmd() {
    if command_exists python3; then
        echo "python3"
    elif command_exists python; then
        # Check if it's Python 3
        if python --version 2>&1 | grep -q "Python 3"; then
            echo "python"
        else
            echo ""
        fi
    else
        echo ""
    fi
}

# Function to get pip command
get_pip_cmd() {
    local python_cmd=$1
    if command_exists pip3; then
        echo "pip3"
    elif command_exists pip; then
        echo "pip"
    elif [[ -n "$python_cmd" ]]; then
        echo "$python_cmd -m pip"
    else
        echo ""
    fi
}

# Check for Python installation
python_cmd=$(get_python_cmd)

if [[ -z "$python_cmd" ]]; then
    echo -e "${BLUE}🎮 Connect 4 Online - Auto Setup${NC}"
    echo "================================================="
    echo -e "${YELLOW}⚠️  Python 3 not found. Installing...${NC}"
    install_python
    python_cmd=$(get_python_cmd)
    if [[ -z "$python_cmd" ]]; then
        echo -e "${RED}❌ Failed to install Python. Please install Python 3.7+ manually.${NC}"
        exit 1
    fi
    echo -e "${GREEN}✅ Python installed successfully!${NC}"
fi

# Check Python version is 3.7+
if ! $python_cmd -c "import sys; sys.exit(0 if sys.version_info >= (3,7) else 1)"; then
    echo -e "${BLUE}🎮 Connect 4 Online - Setup Issue${NC}"
    echo "================================================="
    echo -e "${RED}❌ Python 3.7+ required. Found $($python_cmd --version)${NC}"
    exit 1
fi

# Get pip command
pip_cmd=$(get_pip_cmd "$python_cmd")
if [[ -z "$pip_cmd" ]]; then
    [[ -z "$setup_shown" ]] && { echo -e "${BLUE}🎮 Connect 4 Online - Auto Setup${NC}"; echo "================================================="; setup_shown=1; }
    echo -e "${YELLOW}⚠️  pip not found. Installing...${NC}"
    $python_cmd -m ensurepip --default-pip || {
        echo -e "${RED}❌ Failed to install pip. Please install pip manually.${NC}"
        exit 1
    }
    pip_cmd="$python_cmd -m pip"
    echo -e "${GREEN}✅ pip installed successfully!${NC}"
fi

# Recreate virtual environment if it's broken (e.g. created on a different OS)
if [[ -d "connect4_env" ]] && { ! connect4_env/bin/python3 --version >/dev/null 2>&1 || [[ ! -f "connect4_env/bin/activate" ]]; }; then
    [[ -z "$setup_shown" ]] && { echo -e "${BLUE}🎮 Connect 4 Online - Auto Setup${NC}"; echo "================================================="; setup_shown=1; }
    echo -e "${YELLOW}⚠️  Virtual environment is broken. Recreating...${NC}"
    rm -rf connect4_env
fi

# Create virtual environment if it doesn't exist
if [[ ! -d "connect4_env" ]]; then
    [[ -z "$setup_shown" ]] && { echo -e "${BLUE}🎮 Connect 4 Online - Auto Setup${NC}"; echo "================================================="; setup_shown=1; }
    echo -e "${BLUE}🏗️  Creating virtual environment...${NC}"
    $python_cmd -m venv connect4_env
    echo -e "${GREEN}✅ Virtual environment created!${NC}"
fi

# Activate virtual environment
if [[ "$(detect_os)" == "windows" ]]; then
    source connect4_env/Scripts/activate
else
    source connect4_env/bin/activate
fi

# Check if websockets is already installed
if ! $python_cmd -c "import websockets" >/dev/null 2>&1; then
    [[ -z "$setup_shown" ]] && { echo -e "${BLUE}🎮 Connect 4 Online - Auto Setup${NC}"; echo "================================================="; setup_shown=1; }
    
    # Upgrade pip in virtual environment
    echo -e "${BLUE}⬆️  Upgrading pip...${NC}"
    $python_cmd -m pip install --upgrade pip >/dev/null 2>&1
    
    # Install requirements if requirements.txt exists
    if [[ -f "requirements.txt" ]]; then
        echo -e "${BLUE}📋 Installing Python dependencies...${NC}"
        $python_cmd -m pip install -r requirements.txt >/dev/null 2>&1
    else
        # Install basic dependencies directly
        echo -e "${BLUE}📋 Installing required dependencies...${NC}"
        $python_cmd -m pip install "websockets>=11.0.0" >/dev/null 2>&1
    fi
    
    echo -e "${GREEN}✅ All dependencies installed successfully!${NC}"
    echo "================================================="
fi

# Launch the game
$python_cmd connect4_client.py
