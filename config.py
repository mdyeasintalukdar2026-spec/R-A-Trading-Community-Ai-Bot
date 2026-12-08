import os


def get_env(name: str, default: str = "") -> str:
    value = os.environ.get(name, default)
    return value.strip() if isinstance(value, str) else default


CONFIG = {
    "brand_name": "RA Community Bot",
    "mode": "HIGH_PRECISION_ENGINE",
    "direction_mode": "BOTH",
    "scan_levels": 15,
    "popup_styles": 15,
    "groq_key": get_env("GROQ_AI_API_KEY") or get_env("GROQ_CONSOLE_ACTIVE_NEW"),
    "gemini_key": get_env("GEMINI_AI_API_KEY") or get_env("MASTER_GEMINI_KEY_01"),
    "openrouter_key": get_env("OPENROUTER_API_KEY") or get_env("MASTER_OPENROUTER_KEY_10"),
    "twelve_data_key": get_env("TWELVE_DATA_API_KEY") or get_env("TWELVE_DATA_ACTIVE_NEW"),
    "alpha_vantage_key": get_env("ALPHA_VANTAGE_API_KEY") or get_env("MASTER_ALPHA_VANTAGE_KEY_03"),
    "finnhub_webhook_secret": get_env("FINNHUB_WEBHOOK_SECRET"),
}
