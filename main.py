"""Digital process improvement tracker, deterministic standard library only."""
from dataclasses import dataclass

@dataclass
class Process:
    name: str
    team: str
    hours_per_week: float
    manual_share_pct: float
    data_ready: bool
    owner: str

    @property
    def automation_score(self):
        score = self.manual_share_pct * 0.6 + min(self.hours_per_week, 20) * 2
        if self.data_ready:
            score += 10
        return round(min(score, 100), 1)

    @property
    def weekly_hours_saved(self):
        return round(self.hours_per_week * self.manual_share_pct / 100 * 0.7, 1)

def ranked_processes(processes):
    return sorted(processes, key=lambda p: p.automation_score, reverse=True)

def improvement_summary(processes):
    ranked = ranked_processes(processes)
    return {
        "processes": len(processes),
        "top_candidate": ranked[0].name if ranked else None,
        "total_weekly_hours_saved": round(sum(p.weekly_hours_saved for p in processes), 1),
        "ready_now": [p.name for p in ranked if p.data_ready and p.automation_score >= 60],
    }

def sample_processes():
    return [
        Process("Meeting notes and action summaries", "PMO", 6, 80, True, "PMO intern"),
        Process("Invoice matching checks", "Finance", 12, 70, True, "Finance lead"),
        Process("Manual status reporting", "IT", 8, 85, True, "IT lead"),
        Process("Paper permit filing", "Operations", 5, 60, False, "OT lead"),
    ]

if __name__ == "__main__":
    for p in ranked_processes(sample_processes()):
        print(p.name, "score", p.automation_score, "saves", p.weekly_hours_saved, "hours weekly")
    print(improvement_summary(sample_processes()))
