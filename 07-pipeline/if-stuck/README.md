[← Back to Topic 7](../README.md)

> **Try the step yourself first.** Come here after 15 minutes.

# How the answer works

[Open the working copy](solution.py). It is a finished `3_gold.py`.

```python
delivered["late"] = delivered["minutes"] > 15
```

This adds a True or False value to every delivered order. Exactly 15 minutes is still on time.

```python
late_orders=("late", "sum"),
```

Inside `agg`, each line makes one new column. This one takes `late` and adds it up. True counts as 1, so the sum is the number of late orders.

**Monday has 9 late orders. The whole week has 74.**

You changed one file, and Bronze, Silver and the dashboard stayed the same. That is why pipelines are built in stages.

**Going back:** add the two lines to `3_gold.py`, then run `python 07-pipeline/5_run_pipeline.py` again.
