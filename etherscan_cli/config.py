import os
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

# Configuration paths
CONFIG_DIR = Path.home() / ".etherscan-cli"
CONFIG_FILE = CONFIG_DIR / "config.json"

def get_api_key():
    """Get API key from environment variable."""
    return os.getenv("ETHERSCAN_API_KEY")

def get_default_chain_id():
    """Get default chain ID from environment variable or default to 1 (Mainnet)."""
    return int(os.getenv("ETHERSCAN_CHAIN_ID", "1"))

def ensure_config_dir():
    """Ensure the configuration directory exists."""
    if not CONFIG_DIR.exists():
        CONFIG_DIR.mkdir(parents=True)
