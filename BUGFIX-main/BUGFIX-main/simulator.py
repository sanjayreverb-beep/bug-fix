import psutil
import time
from rich.console import Console
from rich.table import Table
from rich.live import Live
from rich.panel import Panel


class SystemStressor:
    @staticmethod
    def get_current_load():
        cpu_usage = psutil.cpu_percent(interval=1)
        memory = psutil.virtual_memory()
        memory_usage = memory.percent
        
        return {
            "cpu_percent": cpu_usage,
            "memory_percent": memory_usage,
            "available_memory_mb": memory.available / (1024 * 1024),
            "status": "Healthy" if cpu_usage < 90 and memory_usage < 90 else "Risk of Failure"
        }

    @staticmethod
    def predict_failure(threshold=90):
        load = SystemStressor.get_current_load()
        if load["cpu_percent"] > threshold or load["memory_percent"] > threshold:
            return {
                "prediction": "Failure Imminent",
                "type": "OOM" if load["memory_percent"] > threshold else "CPU_Throttle",
                "load": load
            }
        return {
            "prediction": "Stable",
            "load": load
        }


def run_simulation():
    console = Console()
    console.print("[bold cyan]Starting Aegis-Predict System Stress Monitor...[/bold cyan]")
    
    def generate_table():
        status_info = SystemStressor.predict_failure()
        load = status_info["load"]
        
        table = Table(title="System Performance Metrics")
        table.add_column("Metric", style="magenta")
        table.add_column("Value", justify="right", style="green")
        table.add_column("Status", style="bold")
        
        table.add_row("CPU Usage", f"{load['cpu_percent']}%", "Healthy" if load['cpu_percent'] < 90 else "HIGH")
        table.add_row("RAM Usage", f"{load['memory_percent']}%", "Healthy" if load['memory_percent'] < 90 else "HIGH")
        table.add_row("Available RAM", f"{load['available_memory_mb']:.2f} MB", "-")
        
        pred_style = "bold green" if status_info["prediction"] == "Stable" else "bold red"
        table.add_row("System Integrity", f"[{pred_style}]{status_info['prediction']}[/]", "-")
        
        return table

    try:
        with Live(generate_table(), refresh_per_second=1) as live:
            while True:
                live.update(generate_table())
                time.sleep(1)
    except KeyboardInterrupt:
        console.print("\n[bold yellow]Simulation stopped by user.[/bold yellow]")


if __name__ == "__main__":
    run_simulation()
