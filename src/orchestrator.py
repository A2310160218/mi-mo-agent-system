"""
Agent 编排调度器 - 负责任务解析、Agent 分配与结果汇总
"""
import asyncio
import time
import logging
from typing import List, Dict, Any
from rich.console import Console
from rich.table import Table
from agents.base_agent import BaseAgent
from agents.analyst import AnalystAgent
from agents.executor import ExecutorAgent
from agents.reviewer import ReviewerAgent
from agents.decision_maker import DecisionMakerAgent

console = Console()
logger = logging.getLogger(__name__)


class AgentOrchestrator:
    """多 Agent 编排调度核心"""

    def __init__(self):
        self.agents: Dict[str, BaseAgent] = {
            "analyst": AnalystAgent(),
            "executor": ExecutorAgent(),
            "reviewer": ReviewerAgent(),
            "decision_maker": DecisionMakerAgent(),
        }
        self.workflow_registry = {
            "auto": self._auto_workflow,
            "report": self._report_workflow,
            "review": self._review_workflow,
            "pipeline": self._pipeline_workflow,
        }

    def list_agents(self):
        """显示所有已注册的 Agent"""
        table = Table(title="🤖 已注册 Agent")
        table.add_column("Agent", style="cyan")
        table.add_column("角色", style="green")
        table.add_column("状态", style="yellow")

        for name, agent in self.agents.items():
            table.add_row(name, agent.role, "🟢 就绪")
        console.print(table)

    async def execute(self, task: str, workflow_type: str = "auto") -> Dict:
        """
        执行指定工作流

        Args:
            task: 用户任务描述
            workflow_type: 工作流类型

        Returns:
            包含执行结果的字典
        """
        start_time = time.time()
        logger.info(f"开始执行工作流 [{workflow_type}]: {task[:50]}...")

        # 选择工作流
        workflow = self.workflow_registry.get(workflow_type, self._auto_workflow)
        
        # 执行工作流
        result = await workflow(task)
        
        duration = time.time() - start_time
        result["duration"] = duration
        
        logger.info(f"工作流完成，耗时 {duration:.2f}s")
        return result

    async def _auto_workflow(self, task: str) -> Dict:
        """
        自动模式：智能选择 Agent 链

        1. Analyst 分析任务
        2. Executor 执行方案
        3. Reviewer 审核质量
        4. DecisionMaker 决策输出
        """
        agent_calls = 0
        total_tokens = 0

        # Step 1: 分析任务
        console.print("[bold cyan]🔍 Step 1: 分析师分析任务...[/bold cyan]")
        analysis = await self.agents["analyst"].process(task)
        agent_calls += 1
        total_tokens += analysis.get("tokens", 30000)

        # Step 2: 执行方案
        console.print("[bold cyan]⚡ Step 2: 执行者制定方案...[/bold cyan]")
        plan = await self.agents["executor"].process(analysis["output"])
        agent_calls += 1
        total_tokens += plan.get("tokens", 50000)

        # Step 3: 审核
        console.print("[bold cyan]🔎 Step 3: 审核者检查质量...[/bold cyan]")
        review = await self.agents["reviewer"].process(plan["output"])
        agent_calls += 1
        total_tokens += review.get("tokens", 20000)

        # Step 4: 决策输出
        console.print("[bold cyan]🎯 Step 4: 决策者定稿...[/bold cyan]")
        decision = await self.agents["decision_maker"].process(review["output"])
        agent_calls += 1
        total_tokens += decision.get("tokens", 40000)

        return {
            "output": decision["output"],
            "agent_calls": agent_calls,
            "token_usage": total_tokens,
            "workflow": "auto_4_agent"
        }

    async def _report_workflow(self, task: str) -> Dict:
        """报告生成专用工作流"""
        # 分析师 → 执行者 → 审核者 循环审核
        agent_calls = 0
        total_tokens = 0
        max_rounds = 3

        analysis = await self.agents["analyst"].process(
            f"请分析以下需求并生成详细报告框架：{task}"
        )
        agent_calls += 1
        total_tokens += 40000

        current = analysis["output"]
        for round_num in range(max_rounds):
            console.print(f"[dim]📝 审核轮次 {round_num + 1}/{max_rounds}...[/dim]")
            reviewed = await self.agents["reviewer"].process(
                f"请审核并优化以下报告（第{round_num + 1}轮）：{current}"
            )
            agent_calls += 1
            total_tokens += 30000
            current = reviewed["output"]

        return {
            "output": current,
            "agent_calls": agent_calls,
            "token_usage": total_tokens,
            "workflow": "report_3_round"
        }

    async def _review_workflow(self, task: str) -> Dict:
        """多轮审核工作流"""
        agent_calls = 0
        total_tokens = 0

        review_result = await self.agents["reviewer"].process(task)
        agent_calls += 1
        total_tokens += 20000

        decision = await self.agents["decision_maker"].process(
            f"基于以下审核意见做出最终决策：{review_result['output']}"
        )
        agent_calls += 1
        total_tokens += 50000

        return {
            "output": decision["output"],
            "agent_calls": agent_calls,
            "token_usage": total_tokens,
            "workflow": "review_decision"
        }

    async def _pipeline_workflow(self, task: str) -> Dict:
        """数据处理流水线工作流"""
        agent_calls = 0
        total_tokens = 0

        # 并行处理第一阶段
        subtasks = [
            f"{task} (数据清洗部分)",
            f"{task} (特征提取部分)",
            f"{task} (质量验证部分)"
        ]
        
        console.print("[bold cyan]⚡ 并行执行子任务...[/bold cyan]")
        tasks = [self.agents["executor"].process(st) for st in subtasks]
        results = await asyncio.gather(*tasks)
        agent_calls += len(tasks)
        total_tokens += sum(r.get("tokens", 30000) for r in results)

        # 汇总
        combined = "\n".join([r["output"] for r in results])
        final = await self.agents["decision_maker"].process(
            f"请汇总以下并行处理结果，输出最终结论：\n{combined}"
        )
        agent_calls += 1
        total_tokens += 50000

        return {
            "output": final["output"],
            "agent_calls": agent_calls,
            "token_usage": total_tokens,
            "workflow": "pipeline_parallel"
        }
