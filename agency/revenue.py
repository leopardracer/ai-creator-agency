"""Revenue math: roster x posts x rate, minus creator payouts."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Revenue:
    creators: int
    posts_per_creator: int
    rate_per_post: float
    creator_share: float

    @property
    def gross(self) -> float:
        return self.creators * self.posts_per_creator * self.rate_per_post

    @property
    def creator_payout(self) -> float:
        return self.gross * self.creator_share

    @property
    def margin(self) -> float:
        return self.gross - self.creator_payout

    @property
    def yearly_gross(self) -> float:
        return self.gross * 12


SCENARIOS = {
    "starter": Revenue(5, 2, 800, 0.8),
    "growth": Revenue(10, 3, 1200, 0.8),
    "full": Revenue(14, 4, 1800, 0.8),
}


def money(value: float) -> str:
    return f"${value:,.0f}"


def table(rows: dict[str, Revenue]) -> str:
    out = [
        "| Scenario | Creators | Posts / mo | Rate / post | Gross / mo | Creator payout | Your margin |",
        "|---|---:|---:|---:|---:|---:|---:|",
    ]
    for name, r in rows.items():
        out.append(
            f"| {name} | {r.creators} | {r.posts_per_creator} | {money(r.rate_per_post)} "
            f"| **{money(r.gross)}** | {money(r.creator_payout)} | {money(r.margin)} |"
        )
    return "\n".join(out)


def creators_needed(target_gross: float, posts_per_creator: int, rate_per_post: float) -> int:
    """How many creators you need on the roster to hit a monthly gross target."""
    per_creator = posts_per_creator * rate_per_post
    if per_creator <= 0:
        raise ValueError("posts_per_creator and rate_per_post must be positive")
    return int(-(-target_gross // per_creator))
