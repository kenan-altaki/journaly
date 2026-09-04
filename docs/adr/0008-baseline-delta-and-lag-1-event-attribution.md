# Baseline Delta and Lag-1 Event Attribution

To differentiate between instantaneous situational triggers and delayed cumulative stressors without requiring heavy cloud machine learning, Journaly employs a dual-scale statistical attribution engine on-device. Acute impacts are calculated as delta shifts from the user's rolling 14-day baseline immediately following a tagged event, while multi-day carryover effects are evaluated using a cross-day Lag-1 correlation matrix.
