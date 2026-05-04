"""Agent 基类定义"""
from abc import ABC, abstractmethod
from typing import Dict, Any


class BaseAgent(ABC):
    """所有 Agent 的抽象基类"""

    def __init__(self, name: str, role: str, system_prompt: str):
        self.name = name
        self.role = role
        self.system_prompt = system_prompt

    @abstractmethod
    async def process(self, input_text: str) -> Dict[str, Any]:
        """处理输入并返回结果"""
        pass

    def get_info(self) -> Dict:
        return {
            "name": self.name,
            "role": self.role,
            "system_prompt": self.system_prompt[:50] + "..."
        }
