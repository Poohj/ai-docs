class Benchmarker:
    """Validator to score the AI agent's performance against 'Golden Answers'."""
    
    def __init__(self):
        # Sample test cases representing the 'Performance Indicators'
        self.test_cases = [
            {
                "id": "Q001",
                "category": "Standards",
                "question": "What is the purpose of the RRC reconfiguration procedure?",
                "golden_answer_keywords": ["modify", "RRC connection", "handover", "RB"]
            },
            {
                "id": "Q002",
                "category": "Troubleshooting",
                "question": "Analyze logs for PDCP_REESTABLISHMENT_FAILURE.",
                "golden_answer_keywords": ["handover", "timeout", "context"]
            }
        ]

    def score_agent(self, agent_responses):
        """Calculate the compliance score based on keyword matching."""
        total = len(self.test_cases)
        correct = 0
        report = []
        
        for case in self.test_cases:
            response = agent_responses.get(case["id"], "").lower()
            keywords = [k.lower() for k in case["golden_answer_keywords"]]
            
            # Simple keyword matching for score calculation
            matches = sum(1 for k in keywords if k in response)
            is_correct = matches >= (len(keywords) // 2) + 1 # Pass if > 50% match
            
            if is_correct:
                correct += 1
                
            report.append({
                "id": case["id"],
                "category": case["category"],
                "passed": is_correct,
                "score": f"{matches}/{len(keywords)}",
                "actual_response": response,
                "expected_keywords": keywords
            })
            
        final_score = (correct / total) * 100
        return final_score, report
