from typing import Dict


class PerformanceMetricType():
    def passes_standard(self, standards: Dict[str, float]) -> bool:
        return True
