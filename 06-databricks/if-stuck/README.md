[← Back to Topic 6](../README.md)

> **Try the step yourself first.** Come here after 15 minutes.

# How the answer works

[Open the notebook with answers](notebook_with_answers.ipynb). GitHub shows every cell and its result, so you can read it without an account.

```python
trusted = once.filter(~F.col("order_id").startswith("TEST")) \
              .filter(F.col("status") == "delivered")
```

The first filter keeps the rows that are **not** tests. The second keeps the delivered ones. The `\` only means the line continues below.

58 different orders, minus 2 tests and 8 cancelled, leaves **48**. The rules are the same as in pandas, so the answer is the same.

**Going back:** type the two filters into your own notebook and run the last cell again.
