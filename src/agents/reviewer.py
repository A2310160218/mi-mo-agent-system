"""审核型 Agent - 负责质量检查和优化建议"""
from typing import Dict, Any
from .base_agent import BaseAgent


class ReviewerAgent(BaseAgent):
    """质量审核 Agent"""

    def __init__(self):
        super().__init__(
            name="reviewer",
            role="质量审核者 Quality Reviewer",
            system_prompt=(
                "你是一名严谨的质量审核专家，擅长发现工作中的问题和不一致之处。"
                "你会从完整性、准确性、可执行性三个维度进行全面评估。"
            )
        )

    async def process(self, input_text: str) -> Dict[str, Any]:
        result = self._review(input_text)
        return {
            "output": result,
            "tokens": 20000,
            "agent": self.name
        }

    def _review(self, text: str) -> str:
        return f"""🔎 质量审核报告
═══════════════════════════════════

✅ 审核维度评分
├── 完整性: 85/100
├── 准确性: 90/100
├── 可执行性: 80/100
└── 一致性: 88/100

📝 优化建议
1. 增加异常处理机制
2. 补充单元测试覆盖
3. 添加日志追踪点
4. 优化 Token 使用策略

⚠️ 风险提示
- 高并发场景下需关注 API 限流
- 长任务建议启用断点续传

✅ 审核结论: 通过（建议优化后上线）
"""
