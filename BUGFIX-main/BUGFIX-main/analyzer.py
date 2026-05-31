import ast
import os
import subprocess
from radon.complexity import cc_visit
from radon.metrics import mi_visit


class CodeAnalyzer(ast.NodeVisitor):
    def __init__(self):
        self.stats = []

    def visit_FunctionDef(self, node):
        complexity = self._calculate_complexity(node)
        self.stats.append({
            "name": node.name,
            "lineno": node.lineno,
            "complexity": complexity,
            "is_risky": complexity > 10
        })
        self.generic_visit(node)

    def _calculate_complexity(self, node):
        """Simple cyclomatic complexity estimation based on nodes."""
        complexity = 1
        for child in ast.walk(node):
            if isinstance(child, (ast.If, ast.For, ast.While, ast.And, ast.Or, ast.ExceptHandler)):
                complexity += 1
        return complexity
    
def get_health_grade(mi_score: float) -> str:
    """Standard Radon MI grading logic."""
    if mi_score >= 80: return "A (Excellent)"
    if mi_score >= 60: return "B (Good)"
    if mi_score >= 40: return "C (Fair)"
    if mi_score >= 20: return "D (Poor)"
    return "F (Critical)"


def analyze_file(filepath: str):
    if not os.path.exists(filepath):
        return {"error": "File not found"}

    with open(filepath, "r", encoding="utf-8") as f:
        content = f.read()
        tree = ast.parse(content)

    # 1. Basic AST Analysis
    analyzer = CodeAnalyzer()
    analyzer.visit(tree)
    stats = analyzer.stats

    # 2. Radon Maintainability Index
    try:
        mi_score = mi_visit(content, multi=False)
        for stat in stats:
            stat["maintainability_index"] = mi_score
    except Exception as e:
        print(f"Radon MI analysis failed: {e}")

    # 3. Bandit Security Scan (Lightweight version)
    security_issues = []
    try:
        # Running bandit as a subprocess for simplicity in this integration
        result = subprocess.run(["bandit", "-r", filepath, "-f", "txt"], capture_output=True, text=True)
        if "Test results:" in result.stdout:
            security_issues = [line.strip() for line in result.stdout.split('\n') if '>>' in line]
    except Exception as e:
        print(f"Bandit scan failed: {e}")

    return {
        "function_stats": stats,
        "security_issues": security_issues,
        "overall_mi": mi_score if 'mi_score' in locals() else 0,
        "health_grade": get_health_grade(mi_score) if 'mi_score' in locals() else "Unknown"
    }


if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1:
        results = analyze_file(sys.argv[1])
        print(f"--- Analysis for {sys.argv[1]} ---")
        print(f"Overall Maintainability Index: {results['overall_mi']:.2f}")
        print(f"Health Grade: {results['health_grade']}")
        
        print("\nFunction Stats:")
        for res in results['function_stats']:
            risk = "!!! RISKY !!!" if res['is_risky'] else "Safe"
            print(f"  Function: {res['name']} at line {res['lineno']} - Complexity: {res['complexity']} [{risk}]")
        
        if results['security_issues']:
            print("\nSecurity Issues Found:")
            for issue in results['security_issues']:
                print(f"  - {issue}")
        else:
            print("\nNo critical security issues found.")
    else:
        print("Usage: python analyzer.py <filename>")
