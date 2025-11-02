from .conf import ConfigManager
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PROJECT_DIR = os.path.dirname(BASE_DIR)
CONFIG = ConfigManager.load_user_config(root_path=PROJECT_DIR)