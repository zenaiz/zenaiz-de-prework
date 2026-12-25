[Home](../README.md) / **Help**

# Stuck? That’s normal

Every engineer gets stuck, every day. Try this:

1. **Read the last line of the error.** The reason is usually there.
2. **Look in the lists below.**
3. **After 15 minutes, ask your mentor.** Send a picture of the cell and the error.

> [!WARNING]
> Never share a password or a sign-in code with anyone, including your mentor.

**Jump to:** [Databricks](#databricks) · [SQL](#sql) · [Python](#python) · [GitHub](#github)

<a name="databricks"></a>

## Databricks

| What you see | What to do |
|---|---|
| A page asks for a payment card | You are in the wrong place. Close it. Open the [sign-up steps](../3-databricks/README.md#account) and choose **Personal**. |
| The first cell takes a long time | Wait a few minutes. Databricks is starting a computer for you. |
| It asks you to choose compute | Choose **Serverless**. |
| Compute is not available today | Free Edition has a daily limit. Come back tomorrow. Your work is safe. |
| The notebook will not import | Choose the file that ends in **.ipynb**, not the ZIP or the folder. |
| The site does not open at college | Try another network, or ask your coordinator. |

<a name="sql"></a>

## SQL

| What you see | What to do |
|---|---|
| `TABLE_OR_VIEW_NOT_FOUND` for **orders** | Upload **orders.csv** again. Keep **workspace**, **default** and the name **orders**. |
| `TABLE_OR_VIEW_NOT_FOUND` for **gold_orders** | Run the notebook in the [Pipeline topic](../6-pipeline/README.md) first. |
| `PARSE_SYNTAX_ERROR` | Look for a missing comma, quote or word near the place it shows. |
| `UNRESOLVED_COLUMN` | A column name is spelled differently, or text has no quotes. Write `'delivered'`. |
| `invalid syntax` in a SQL cell | The first line must be `%sql`. |
| No rows appear | Check the date. It must look like `'2026-11-30'`. |

<a name="python"></a>

## Python

| What you see | What to do |
|---|---|
| `NameError` | You skipped a cell. Run the cells of that part from its beginning. |
| `IndentationError` | Lines inside `if` and `for` start with four spaces. |
| `SyntaxError` | Look for a missing bracket, quote or colon `:`. |
| My number is not 1411 | Check the date in step 9. Then run Part 3 again from the top. |

<a name="github"></a>

## GitHub

| What you see | What to do |
|---|---|
| No **Use this template** button | Sign in, then open the link again. |
| No pencil on the diary | You are looking at the ZENAIZ page. Open **your own copy**. |
| Your copy says **Public** | Ask your mentor to help you make it private. |
| Your change is not there | Choose **Commit changes** in the small window too. Then refresh the page. |

**Want to start a file again?** Open the ZENAIZ page, download the original file and use that.

<details><summary>For college lab teams</summary>

Students need a browser and access to github.com and databricks.com. Nothing is installed on the laptops.

</details>
