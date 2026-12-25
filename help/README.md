[Home](../README.md) / **Help**

# Stuck? That’s normal

Every engineer gets stuck, every day. Try this:

1. **Find the line with the word Error.** It says what is wrong.
2. **Look in the lists below.**
3. **After 15 minutes, ask your mentor.** Send a picture of the cell and the error.

An error looks like this. The important part is marked.

<p><img src="images/db-13-error.webp" width="100%" alt="A cell with an error. The line SyntaxError: unterminated string literal is marked"></p>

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
| The import fails | Choose **mangolane_notebooks.zip**, from the **notebooks** folder. Don’t choose the big ZIP that you downloaded from GitHub. |
| **Run all** stops in the tour notebook | One cell there has a mistake on purpose. Fix it first. |
| The site does not open at college | Try another network, or ask your coordinator. |

<a name="sql"></a>

## SQL

| What you see | What to do |
|---|---|
| `TABLE_OR_VIEW_NOT_FOUND` for **orders**, **stores** or **customers** | [Upload that file](../3-databricks/README.md#upload) again. Keep **workspace** and **default**, and check the table name. |
| `TABLE_OR_VIEW_NOT_FOUND` for **gold_daily** | Run **8 Pipeline** first. |
| `PARSE_SYNTAX_ERROR` | Look for a missing comma, quote or word near the place it shows. |
| `UNRESOLVED_COLUMN` | A column name is spelled differently, or text has no quotes. Write `'delivered'`. |
| `MISSING_AGGREGATION` | A column after `SELECT` is not in `GROUP BY`. Add it there. |
| `invalid syntax` in a SQL cell | The first line must be `%sql`. |
| No rows appear | Check the date. It must look like `'2026-11-30'`. |

<a name="python"></a>

## Python

| What you see | What to do |
|---|---|
| `NameError` | You skipped a cell. Run the notebook again from the top. |
| `IndentationError` | Lines inside `if`, `for` and `def` start with four spaces. |
| `SyntaxError` | Look for a missing bracket, quote or colon `:`. |
| `KeyError` | The name inside `[" "]` is spelled differently. |
| My number is not 1411 | Check the date and the status in your filter. Then run the notebook again from the top. |

<a name="github"></a>

## GitHub

| What you see | What to do |
|---|---|
| No **Use this template** button | Sign in, then open the link again. |
| No pencil on the diary | You are on the ZENAIZ page. Open **your own copy**. |
| Your copy says **Public** | Ask your mentor to help you make it private. |
| Clone, push, pull or a team repo | Open the [GitHub Guide](../2-github/GitHub-Guide.pdf). Page 17 lists the messages and fixes. |
| Your change is not there | Choose **Commit changes** in the small window too. Then refresh the page. |

**Want to start a notebook again?** Import **mangolane_notebooks.zip** one more time. Databricks makes a fresh copy.
