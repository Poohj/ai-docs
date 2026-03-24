import os

class TroubleShooter:
    """Agent for automated Root Cause Analysis (RCA) from network logs."""
    
    def __init__(self, log_path="data/network_logs.txt"):
        self.log_path = log_path
        self.is_mock = os.getenv("MOCK_AI", "false").lower() == "true"
        
    def analyze_logs(self):
        """Analyze current logs and identify potential issues."""
        if not os.path.exists(self.log_path):
            return "Log file not found."
            
        with open(self.log_path, "r") as f:
            logs = f.readlines()
            
        # Filter for ERROR or ALARM levels
        critical_logs = [log.strip() for log in logs if "ERROR" in log or "ALARM" in log]
        
        if self.is_mock:
            return self._mock_analysis(critical_logs)
            
        # In a real implementation, you would pass these logs to an LLM
        return f"Found {len(critical_logs)} critical events. Sample: {critical_logs[0]}"

    def _mock_analysis(self, logs):
        """Simulate LLM-based RCA for demonstration."""
        analysis = "[RCA Report]\n"
        analysis += f"Primary Event: {logs[0]}\n"
        analysis += "Root Cause: Handover execution failure due to PDCP re-establishment timeout.\n"
        analysis += "Recommendation: Check Radio Link quality and UE context synchronization.\n"
        return analysis
