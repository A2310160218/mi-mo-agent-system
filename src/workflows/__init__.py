"""工作流定义"""
from typing import Dict, Any


class BaseWorkflow:
    """工作流基类"""

    def __init__(self, name: str, description: str):
        self.name = name
        self.description = description

    def get_info(self) -> Dict:
        return {"name": self.name, "description": self.description}
