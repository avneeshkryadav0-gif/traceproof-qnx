from dataclasses import dataclass

@dataclass
class Finding:
    severity: str
    kind: str
    tid: int
    duration_ms: float
    message: str
    fix_suggestion: str = ""