"""
career.charts
~~~~~~~~~~~~~
Generates clean, light-theme Matplotlib visualizations (as base64 PNG URIs)
for skills-wise comparison across CV-Based and Goal-Based career matches.
"""

from __future__ import annotations

import base64
import io

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np


def build_skills_chart(cv_recs: list[dict], goal_recs: list[dict]) -> str:
    """
    Build a 2-panel Matplotlib figure comparing Matched vs Missing skills
    and Skill Coverage % across CV-Based and Goal-Based recommendations.

    Returns a base64-encoded ``data:image/png;base64,...`` URI (or "" if empty).
    """
    combined = []
    for r in (cv_recs or [])[:3]:
        combined.append({
            "label": f"[CV] {r['title'][:26]}",
            "matched": len(r.get("matched_skills") or []),
            "missing": len(r.get("missing_skills") or []),
            "match_pct": r.get("skill_coverage", r.get("match_score", 0)),
        })
    for r in (goal_recs or [])[:3]:
        combined.append({
            "label": f"[Goal] {r['title'][:24]}",
            "matched": len(r.get("matched_skills") or []),
            "missing": len(r.get("missing_skills") or []),
            "match_pct": r.get("skill_coverage", r.get("match_score", 0)),
        })

    if not combined:
        return ""

    # Reverse so top item is at the top of horizontal barh
    combined = combined[::-1]
    labels = [c["label"] for c in combined]
    matched = np.array([c["matched"] for c in combined])
    missing = np.array([c["missing"] for c in combined])
    match_pct = np.array([c["match_pct"] for c in combined])
    gap_pct = 100 - match_pct
    y = np.arange(len(labels))

    plt.rcParams.update({
        "font.family": "DejaVu Sans",
        "axes.edgecolor": "#e2e8f0",
        "axes.linewidth": 0.8,
    })

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.5, max(3.6, 0.65 * len(labels) + 1.4)), dpi=140)
    fig.patch.set_facecolor("#ffffff")

    # ── Panel 1: Matched vs Missing Skills Count ─────────────────────────
    ax1.set_facecolor("#f8fafc")
    ax1.barh(y, matched, height=0.55, color="#10b981", label="Matched Skills")
    ax1.barh(y, missing, left=matched, height=0.55, color="#ef4444", alpha=0.85, label="Missing Skills (Gap)")
    ax1.set_yticks(y)
    ax1.set_yticklabels(labels, fontsize=8.5, color="#1e293b", fontweight="normal")
    ax1.set_xlabel("Number of Skills", fontsize=9, color="#475569", fontweight="bold")
    ax1.set_title("Skills Breakdown: Matched vs Missing", fontsize=10.5, color="#0f172a", fontweight="bold", pad=10)
    ax1.grid(axis="x", linestyle="--", alpha=0.45, color="#cbd5e1")
    ax1.set_axisbelow(True)
    ax1.spines["top"].set_visible(False)
    ax1.spines["right"].set_visible(False)
    ax1.legend(loc="lower right", fontsize=8, frameon=True, facecolor="#ffffff", edgecolor="#e2e8f0")

    for i, (m, g) in enumerate(zip(matched, missing)):
        if m > 0:
            ax1.text(m / 2, i, str(m), va="center", ha="center", color="#ffffff", fontsize=8, fontweight="bold")
        if g > 0:
            ax1.text(m + g / 2, i, str(g), va="center", ha="center", color="#ffffff", fontsize=8, fontweight="bold")

    # ── Panel 2: Skill Coverage % vs Gap % ───────────────────────────────
    ax2.set_facecolor("#f8fafc")
    ax2.barh(y, match_pct, height=0.55, color="#3b5bdb", label="Matched %")
    ax2.barh(y, gap_pct, left=match_pct, height=0.55, color="#fecaca", label="Gap %")
    ax2.set_yticks(y)
    ax2.set_yticklabels(["" for _ in labels])
    ax2.set_xlim(0, 105)
    ax2.set_xlabel("Percentage (%)", fontsize=9, color="#475569", fontweight="bold")
    ax2.set_title("Role Readiness: Match % vs Gap %", fontsize=10.5, color="#0f172a", fontweight="bold", pad=10)
    ax2.grid(axis="x", linestyle="--", alpha=0.45, color="#cbd5e1")
    ax2.set_axisbelow(True)
    ax2.spines["top"].set_visible(False)
    ax2.spines["right"].set_visible(False)
    ax2.legend(loc="lower right", fontsize=8, frameon=True, facecolor="#ffffff", edgecolor="#e2e8f0")

    for i, pct in enumerate(match_pct):
        ax2.text(min(96, max(6, pct + 2)), i, f"{pct}%", va="center", ha="left", color="#1e293b", fontsize=8, fontweight="bold")

    plt.tight_layout(pad=1.6)
    buf = io.BytesIO()
    fig.savefig(buf, format="png", bbox_inches="tight", facecolor="#ffffff")
    plt.close(fig)
    buf.seek(0)
    b64 = base64.b64encode(buf.read()).decode("ascii")
    return f"data:image/png;base64,{b64}"
