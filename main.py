import os
from knowledge_base import KnowledgeBase
from troubleshooter import TroubleShooter
from benchmarker import Benchmarker

# Enable MOCK_AI for demonstration without API keys
os.environ["MOCK_AI"] = "true"

def run_demo():
    print("=== Telecom AI Agent Prototype Demo ===\n")
    
    # 1. Knowledge Retrieval
    kb = KnowledgeBase()
    kb.initialize()
    print("Question: What is RRC Reconfiguration?")
    kb_response = kb.query("What is RRC Reconfiguration?")
    print(f"Agent Response: {kb_response}\n")
    
    # 2. Automated Troubleshooting (RCA)
    ts = TroubleShooter()
    print("Action: Analyzing recent network logs...")
    ts_response = ts.analyze_logs()
    print(f"Agent Response:\n{ts_response}\n")
    
    # 3. Benchmarking (Performance Indicator)
    print("Action: Running Performance Benchmarking...")
    bm = Benchmarker()
    # Mocking responses for the benchmark
    mock_responses = {
        "Q001": kb_response,
        "Q002": ts_response
    }
    
    score, report = bm.score_agent(mock_responses)
    print(f"=== Final Compliance Score: {score}% ===\n")
    for item in report:
        status = "✅ PASSED" if item["passed"] else "❌ FAILED"
        print(f"[{item['id']}] Category: {item['category']} -> {status}")
        print(f" - Match Rate: {item['score']}")
        if not item["passed"]:
            print(f" - Actual Response: {item['actual_response']}")
            print(f" - Missing Keywords: {[k for k in item['expected_keywords'] if k not in item['actual_response'].lower()]}")
        print("-" * 30)

if __name__ == "__main__":
    run_demo()
