"""Analytical calculation engine for Journaly Alpha:
- Rolling 14-day baseline affect
- Trigger Matrix with association transparency & sample size N (ADR-0021)
- Predicted Daily Score vs Subjective Daily Mood
- Recovery Latency following negative delta excursions
- Engine Diagnostic statistical power summary (ADR-0009, ADR-0023)
"""

import math
from datetime import datetime, timedelta, timezone

from pydantic import BaseModel

from app.domain.models import DailyMood, JournalEntry, MomentaryEmotion, SleepAnchor


class BaselineAffect(BaseModel):
    mean_valence: float = 0.0
    mean_energy: float = 0.0
    sample_size: int = 0
    standard_deviation_valence: float = 0.0
    standard_deviation_energy: float = 0.0


class TriggerMatrixItem(BaseModel):
    context_factor: str
    sample_size_n: int
    mean_valence_delta: float
    mean_energy_delta: float
    statistical_confidence: (
        str  # "Insufficient (N < 3)" | "Emerging (N >= 3)" | "Robust (N >= 10)"
    )
    association_note: str = (
        "Behavioral correlation only; does not establish medical causation."
    )


class DailyScoreComparison(BaseModel):
    date: str
    has_daily_mood: bool
    subjective_valence: float | None = None
    subjective_energy: float | None = None
    is_retrospective: bool = False
    has_predicted_score: bool
    predicted_valence: float | None = None
    predicted_energy: float | None = None
    divergence_score: float | None = (
        None  # Euclidean distance between predicted and subjective
    )
    momentary_count: int = 0


class RecoveryLatencyRecord(BaseModel):
    trigger_time: str
    initial_valence: float
    recovery_time: str
    recovered_valence: float
    latency_minutes: int
    context_factor: str | None = None


class EngineDiagnosticSummary(BaseModel):
    alpha_day_count: int  # Days of data collected out of 30
    total_momentary_emotions: int
    total_daily_moods: int
    total_sleep_anchors: int
    total_journal_entries: int
    rolling_baseline: BaselineAffect
    trigger_matrix: list[TriggerMatrixItem]
    daily_score_comparisons: list[DailyScoreComparison]
    recovery_latency_events: list[RecoveryLatencyRecord]
    alpha_readiness_status: str


def compute_baseline_affect(
    emotions: list[MomentaryEmotion], window_days: int = 14
) -> BaselineAffect:
    """Computes rolling baseline affect over the specified window."""
    if not emotions:
        return BaselineAffect()

    now = datetime.now(timezone.utc)
    cutoff = now - timedelta(days=window_days)

    # Filter within window
    window_emotions = [e for e in emotions if e.created_at >= cutoff]
    if not window_emotions:
        window_emotions = emotions  # Fallback to all if recent is empty

    n = len(window_emotions)
    valences = [e.valence for e in window_emotions]
    energies = [e.energy for e in window_emotions]

    mean_v = sum(valences) / n
    mean_e = sum(energies) / n

    var_v = sum((v - mean_v) ** 2 for v in valences) / n if n > 1 else 0.0
    var_e = sum((e - mean_e) ** 2 for e in energies) / n if n > 1 else 0.0

    return BaselineAffect(
        mean_valence=round(mean_v, 3),
        mean_energy=round(mean_e, 3),
        sample_size=n,
        standard_deviation_valence=round(math.sqrt(var_v), 3),
        standard_deviation_energy=round(math.sqrt(var_e), 3),
    )


def compute_trigger_matrix(
    emotions: list[MomentaryEmotion], baseline: BaselineAffect
) -> list[TriggerMatrixItem]:
    """
    Computes Trigger Matrix association deltas per context factor (ADR-0008, ADR-0021).
    delta_V = mean(valence_with_factor) - baseline_valence
    """
    factor_valences: dict[str, list[float]] = {}
    factor_energies: dict[str, list[float]] = {}

    for e in emotions:
        for factor in e.context_factors:
            clean_factor = factor.strip()
            if not clean_factor:
                continue
            factor_valences.setdefault(clean_factor, []).append(e.valence)
            factor_energies.setdefault(clean_factor, []).append(e.energy)

    matrix: list[TriggerMatrixItem] = []
    for factor, v_list in factor_valences.items():
        n = len(v_list)
        e_list = factor_energies[factor]
        avg_v = sum(v_list) / n
        avg_e = sum(e_list) / n

        delta_v = avg_v - baseline.mean_valence
        delta_e = avg_e - baseline.mean_energy

        if n >= 10:
            conf = "Robust (N >= 10)"
        elif n >= 3:
            conf = "Emerging (N >= 3)"
        else:
            conf = "Insufficient (N < 3)"

        matrix.append(
            TriggerMatrixItem(
                context_factor=factor,
                sample_size_n=n,
                mean_valence_delta=round(delta_v, 3),
                mean_energy_delta=round(delta_e, 3),
                statistical_confidence=conf,
            )
        )

    # Sort matrix by absolute valence impact descending
    matrix.sort(key=lambda item: abs(item.mean_valence_delta), reverse=True)
    return matrix


def compute_daily_score_comparisons(
    emotions: list[MomentaryEmotion], daily_moods: list[DailyMood]
) -> list[DailyScoreComparison]:
    """
    Computes Predicted Daily Score from momentary check-ins and compares
    against subjective Daily Mood per day.
    """
    # Group emotions by date (YYYY-MM-DD)
    day_emotions: dict[str, list[MomentaryEmotion]] = {}
    for e in emotions:
        d_str = e.created_at.strftime("%Y-%m-%d")
        day_emotions.setdefault(d_str, []).append(e)

    # Map daily moods by date
    mood_by_date: dict[str, DailyMood] = {m.date: m for m in daily_moods}

    all_dates = sorted(
        set(list(day_emotions.keys()) + list(mood_by_date.keys())), reverse=True
    )

    comparisons: list[DailyScoreComparison] = []
    for d in all_dates:
        m = mood_by_date.get(d)
        d_emos = day_emotions.get(d, [])

        has_pred = len(d_emos) > 0
        pred_v: float | None = None
        pred_e: float | None = None
        divergence: float | None = None

        if has_pred:
            pred_v = round(sum(e.valence for e in d_emos) / len(d_emos), 2)
            pred_e = round(sum(e.energy for e in d_emos) / len(d_emos), 2)

        has_mood = m is not None
        subj_v = m.valence if m else None
        subj_e = m.energy if m else None
        is_retro = m.is_retrospective if m else False

        if has_pred and has_mood:
            # Euclidean divergence between predicted and subjective
            divergence = round(
                math.sqrt((pred_v - subj_v) ** 2 + (pred_e - subj_e) ** 2), 3
            )

        comparisons.append(
            DailyScoreComparison(
                date=d,
                has_daily_mood=has_mood,
                subjective_valence=subj_v,
                subjective_energy=subj_e,
                is_retrospective=is_retro,
                has_predicted_score=has_pred,
                predicted_valence=pred_v,
                predicted_energy=pred_e,
                divergence_score=divergence,
                momentary_count=len(d_emos),
            )
        )

    return comparisons


def compute_recovery_latency(
    emotions: list[MomentaryEmotion],
    negative_threshold: float = -0.5,
    recovery_threshold: float = -0.2,
) -> list[RecoveryLatencyRecord]:
    """
    Finds recovery latency: duration in minutes for affect to return to baseline
    after an acute negative excursion.
    """
    sorted_emotions = sorted(emotions, key=lambda e: e.created_at)
    records: list[RecoveryLatencyRecord] = []

    i = 0
    while i < len(sorted_emotions):
        e = sorted_emotions[i]
        if e.valence <= negative_threshold:
            # Find subsequent recovery check-in
            recovered = None
            for j in range(i + 1, len(sorted_emotions)):
                cand = sorted_emotions[j]
                if cand.valence >= recovery_threshold:
                    recovered = cand
                    break
            if recovered:
                delta_mins = int(
                    (recovered.created_at - e.created_at).total_seconds() / 60
                )
                factor = e.context_factors[0] if e.context_factors else None
                records.append(
                    RecoveryLatencyRecord(
                        trigger_time=e.created_at.strftime("%Y-%m-%d %H:%M"),
                        initial_valence=e.valence,
                        recovery_time=recovered.created_at.strftime("%Y-%m-%d %H:%M"),
                        recovered_valence=recovered.valence,
                        latency_minutes=delta_mins,
                        context_factor=factor,
                    )
                )
        i += 1

    return records


def build_engine_diagnostic_summary(
    emotions: list[MomentaryEmotion],
    daily_moods: list[DailyMood],
    sleep_anchors: list[SleepAnchor],
    journal_entries: list[JournalEntry],
) -> EngineDiagnosticSummary:
    """Aggregates comprehensive diagnostics to validate alpha statistical feasibility."""
    unique_days = set()
    for e in emotions:
        unique_days.add(e.created_at.strftime("%Y-%m-%d"))
    for m in daily_moods:
        unique_days.add(m.date)
    for s in sleep_anchors:
        unique_days.add(s.date)
    for j in journal_entries:
        unique_days.add(j.created_at.strftime("%Y-%m-%d"))

    day_count = len(unique_days)
    baseline = compute_baseline_affect(emotions)
    trigger_matrix = compute_trigger_matrix(emotions, baseline)
    daily_comps = compute_daily_score_comparisons(emotions, daily_moods)
    recovery_events = compute_recovery_latency(emotions)

    # Readiness status
    if day_count >= 30 and len(emotions) >= 60:
        readiness = "Alpha Complete (30 Days Achieved - High Statistical Power)"
    elif day_count >= 14:
        readiness = "Mid-Alpha Progress (Baseline Formed, Observing Lag-1 Trends)"
    elif day_count > 0:
        readiness = f"Alpha In Progress ({day_count}/30 Days Logged)"
    else:
        readiness = "Awaiting Day 1 Alpha Data Collection"

    return EngineDiagnosticSummary(
        alpha_day_count=day_count,
        total_momentary_emotions=len(emotions),
        total_daily_moods=len(daily_moods),
        total_sleep_anchors=len(sleep_anchors),
        total_journal_entries=len(journal_entries),
        rolling_baseline=baseline,
        trigger_matrix=trigger_matrix,
        daily_score_comparisons=daily_comps,
        recovery_latency_events=recovery_events,
        alpha_readiness_status=readiness,
    )
