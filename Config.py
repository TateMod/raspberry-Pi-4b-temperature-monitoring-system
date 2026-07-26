#config
import json

class Config:
    def __init__(self, config_file="config.json"):
        """Loads setting from a JSON file."""
        self.config_file = config_file
        self.settings = self.load_settings()
    
    def load_settings(self):#loads setting from config
        try:
            with open(self.config_file, "r") as file:
                settings = json.load(file)
                return settings
        except FileNotFoundError:
            return {"threshold": 35.0}  # Default threshold 35  change whe using simulated data and foralert too
    
    def get_threshold(self):#returns threshold values
        return self.settings.get("threshold", 35.0) # 35