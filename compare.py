"""AI Tools Comparison Script — fetch and compare AI model prices and features."""
import json
from dataclasses import dataclass

@dataclass
class AIModel:
    name: str
    provider: str
    input_price: float  # per 1M tokens
    output_price: float  # per 1M tokens
    context_window: int  # tokens
    speed: str  # fast/medium/slow
    best_for: str

MODELS_2026 = [
    AIModel("GPT-4o", "OpenAI", 2.50, 10.00, 128000, "fast", "General purpose, vision"),
    AIModel("GPT-4o-mini", "OpenAI", 0.15, 0.60, 128000, "fast", "Cost-effective tasks"),
    AIModel("Claude 4.6 Opus", "Anthropic", 15.00, 75.00, 1000000, "medium", "Complex reasoning, coding"),
    AIModel("Claude 4.6 Sonnet", "Anthropic", 3.00, 15.00, 200000, "fast", "Balanced quality/speed"),
    AIModel("Claude Haiku 4.5", "Anthropic", 0.80, 4.00, 200000, "fast", "Fast, affordable"),
    AIModel("Gemini 2.0 Pro", "Google", 1.25, 5.00, 2000000, "fast", "Long context, multimodal"),
    AIModel("Gemini 2.0 Flash", "Google", 0.10, 0.40, 1000000, "fast", "Cheapest, fast"),
    AIModel("Llama 3.3 70B", "Meta", 0.00, 0.00, 128000, "medium", "Open source, self-hosted"),
    AIModel("Mistral Large", "Mistral", 2.00, 6.00, 128000, "fast", "European, multilingual"),
    AIModel("DeepSeek V3", "DeepSeek", 0.27, 1.10, 128000, "fast", "Coding, math, cheap"),
]

def compare_models(sort_by: str = "input_price") -> str:
    """Compare AI models in a formatted table."""
    sorted_models = sorted(MODELS_2026, key=lambda m: getattr(m, sort_by))
    lines = [f"{'Model':<22} {'Provider':<12} {'Input $/1M':>10} {'Output $/1M':>11} {'Context':>10} {'Speed':<8} {'Best For'}"]
    lines.append("-" * 110)
    for m in sorted_models:
        ctx = f"{m.context_window//1000}K"
        lines.append(f"{m.name:<22} {m.provider:<12} ${m.input_price:>8.2f} ${m.output_price:>9.2f} {ctx:>10} {m.speed:<8} {m.best_for}")
    return "\n".join(lines)

def cost_calculator(input_tokens: int, output_tokens: int) -> str:
    """Calculate cost for each model given token counts."""
    lines = [f"Cost for {input_tokens:,} input + {output_tokens:,} output tokens:\n"]
    costs = []
    for m in MODELS_2026:
        cost = (input_tokens / 1_000_000 * m.input_price) + (output_tokens / 1_000_000 * m.output_price)
        costs.append((m.name, cost))
    costs.sort(key=lambda x: x[1])
    for name, cost in costs:
        lines.append(f"  {name:<22} ${cost:.4f}")
    return "\n".join(lines)

def find_best_for(task: str) -> list[AIModel]:
    """Find best models for a specific task."""
    task_lower = task.lower()
    return [m for m in MODELS_2026 if any(w in m.best_for.lower() for w in task_lower.split())]

if __name__ == "__main__":
    print("=== AI Models Comparison (March 2026) ===\n")
    print(compare_models())
    print("\n" + "=" * 60)
    print(cost_calculator(10000, 2000))
    print("\n=== Best for coding ===")
    for m in find_best_for("coding"):
        print(f"  {m.name} ({m.provider}) — ${m.input_price}/1M input")
