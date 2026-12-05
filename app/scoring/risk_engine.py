class RiskEngine:

    def calculate(self, change):

        score = 0

        if change.get("environment") == "production":
            score += 30

        if change.get("criticality") == "high":
            score += 30

        if change.get("affected_nodes", 0) > 5:
            score += 20

        score += change.get("previous_failures", 0) * 10

        if not change.get("rollback_available", True):
            score += 15

        return min(score, 100)