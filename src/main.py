"""
多智能体协同运营自动化系统 - 主入口
Multi-Agent Collaborative Operations Automation System
"""
import asyncio
import logging
from typing import Optional
from rich.console import Console
from rich.panel import Panel
from orchestrator import AgentOrchestrator

console = Console()
logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")


def display_banner():
    banner = """
╔══════════════════════════════════════════════════════╗
║    Multi-Agent Collaborative Operations System       ║
║          多智能体协同运营自动化系统                      ║
║         Powered by XiaoMi MiMo 100T Token             ║
╚══════════════════════════════════════════════════════╝
    """
    console.print(Panel(banner, style="bold cyan"))


async def run_workflow(task: str, workflow_type: str = "auto"):
    """
    运行多 Agent 工作流

    Args:
        task: 任务描述
        workflow_type: 工作流类型 (auto/report/review/pipeline)
    """
    orchestrator = AgentOrchestrator()
    display_banner()
    
    console.print(f"\n[bold yellow]📋 任务:[/bold yellow] {task}")
    console.print(f"[bold blue]🔧 工作流:[/bold blue] {workflow_type}\n")
    
    result = await orchestrator.execute(task, workflow_type)
    
    console.print("\n[bold green]✅ 工作流执行完成[/bold green]")
    console.print(f"\n[bold]📊 最终输出:[/bold]\n{result['output']}")
    console.print(f"\n[dim]⏱  耗时: {result['duration']:.2f}s | "
                  f"🤖 Agent 调用: {result['agent_calls']} | "
                  f"📝 Token 消耗: ~{result['token_usage']:,}[/dim]")
    
    return result


def main():
    import typer
    app = typer.Typer()
    
    @app.command()
    def run(
        task: str = typer.Argument(..., help="任务描述"),
        workflow: str = typer.Option("auto", "--workflow", "-w", help="工作流类型"),
        parallel: bool = typer.Option(False, "--parallel", "-p", help="启用并行处理"),
    ):
        """运行多 Agent 协同工作流"""
        asyncio.run(run_workflow(task, workflow))
    
    @app.command()
    def list_agents():
        """列出所有可用 Agent"""
        orchestrator = AgentOrchestrator()
        orchestrator.list_agents()
    
    @app.command()
    def version():
        """显示版本信息"""
        console.print("MiMo Multi-Agent System v1.0.0")
    
    app()


if __name__ == "__main__":
    main()
