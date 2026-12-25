[← Back to Topic 3](README.md)

# If you want to go further

This page is optional.

**Challenge.** How many of Monday’s rows have no rider? How many of those were delivered?

Write a new file beside the others and start with the first lines of `1_open_the_file.py`.

<details><summary>Compare</summary>

```python
no_rider = orders[orders["rider_id"].isna()]
print(len(no_rider))
print(no_rider["status"].str.strip().str.lower().value_counts())
```

There are **12**: 8 were cancelled and 4 were delivered. Two of those four are the test orders, so 2 real deliveries have no rider. A cancelled order has no rider, and that is normal. A delivered order with no rider is a gap in the records. The same empty cell can mean two different things.

</details>

**Read more:** [10 minutes to pandas](https://pandas.pydata.org/docs/user_guide/10min.html)
