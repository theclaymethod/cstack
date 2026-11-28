# Synthetic app

This fixture has four independent areas: media selection and loading, watched history, background jobs, and account registration. Adapters are supplied by callers. `fetch` schedules callbacks; callbacks may arrive in any order. The history store persists across instances and implements Python set membership, add, and discard. No implementation of its external adapter is supplied. Registration timestamps are integer ticks, including zero. There are no live services or credentials. Files may be imported to run local checks.
