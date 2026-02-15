"""Setup script for creating virtual environment and installing dependencies."""

import subprocess
import sys
import os


def main():
    """Setup backend environment."""
    print("Setting up AI Community Access Assistant backend...")
    
    # Check Python version
    if sys.version_info < (3, 11):
        print("Error: Python 3.11 or higher is required")
        sys.exit(1)
    
    print(f"✓ Python {sys.version_info.major}.{sys.version_info.minor} detected")
    
    # Create virtual environment
    print("\nCreating virtual environment...")
    subprocess.run([sys.executable, "-m", "venv", "venv"], check=True)
    print("✓ Virtual environment created")
    
    # Determine pip path
    if os.name == 'nt':  # Windows
        pip_path = os.path.join("venv", "Scripts", "pip")
    else:  # Unix/Linux/Mac
        pip_path = os.path.join("venv", "bin", "pip")
    
    # Upgrade pip
    print("\nUpgrading pip...")
    subprocess.run([pip_path, "install", "--upgrade", "pip"], check=True)
    print("✓ Pip upgraded")
    
    # Install dependencies
    print("\nInstalling dependencies...")
    subprocess.run([pip_path, "install", "-r", "requirements.txt"], check=True)
    print("✓ Dependencies installed")
    
    # Create .env if it doesn't exist
    if not os.path.exists(".env"):
        print("\nCreating .env file from .env.example...")
        with open(".env.example", "r") as src, open(".env", "w") as dst:
            dst.write(src.read())
        print("✓ .env file created")
        print("\n⚠️  Please edit .env and add your API keys")
    
    print("\n✅ Setup complete!")
    print("\nNext steps:")
    print("1. Activate virtual environment:")
    if os.name == 'nt':
        print("   venv\\Scripts\\activate")
    else:
        print("   source venv/bin/activate")
    print("2. Edit .env and add your API keys")
    print("3. Start Docker services: docker-compose up -d")
    print("4. Run the server: uvicorn app.main:app --reload")


if __name__ == "__main__":
    main()
