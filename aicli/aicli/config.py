import json
from pathlib import Path

CONFIG_DIR = Path.home() / ".config" / "aicli"
CONFIG_FILE = CONFIG_DIR / "config.json"

DEFAULT_CONFIG = {
    "api_key": "",
    "history_enabled": True,
    "model": "claude-haiku-4-5-20251001",
}


def load_config() -> dict:
    if not CONFIG_FILE.exists():
        return DEFAULT_CONFIG.copy()
    with open(CONFIG_FILE) as f:
        saved = json.load(f)
    config = DEFAULT_CONFIG.copy()
    config.update(saved)
    return config


def save_config(config: dict):
    CONFIG_DIR.mkdir(parents=True, exist_ok=True)
    with open(CONFIG_FILE, "w") as f:
        json.dump(config, f, indent=2)


def configure_interactive():
    config = load_config()
    print("aicli Configuration")
    print("=" * 40)

    api_key = input(f"Anthropic API key [{_mask(config['api_key'])}]: ").strip()
    if api_key:
        config["api_key"] = api_key

    history = input(f"Enable history? (y/n) [{'y' if config['history_enabled'] else 'n'}]: ").strip().lower()
    if history in ("y", "n"):
        config["history_enabled"] = history == "y"

    model = input(f"Model [{config['model']}]: ").strip()
    if model:
        config["model"] = model

    save_config(config)
    print("\nConfiguration saved!")


def _mask(key: str) -> str:
    if not key:
        return "not set"
    return key[:8] + "..." + key[-4:]
