# Slide 1: Title Slide

## Pandas for Beginners

### Your First Step into Data Analysis

**Jules**

---

# Slide 2: What is Pandas?

*   A fast, powerful, and easy-to-use open-source data analysis and manipulation tool.
*   Built on top of the Python programming language.
*   The name "Pandas" is derived from "Panel Data" - an econometrics term for multidimensional data.
*   It's a foundational library for data science in Python.

---

# Slide 3: Why Use Pandas?

*   **Simplifies Data Handling:** Easily read and write data from/to various formats (CSV, Excel, SQL databases).
*   **Powerful Data Manipulation:** Effortlessly clean, filter, transform, and reshape your data.
*   **Handles Missing Data:** Provides intuitive ways to find and fill missing values.
*   **Great for Analysis:** Built-in tools for statistical analysis and data visualization.
*   **Integrates Seamlessly:** Works well with other data science libraries like NumPy, Matplotlib, and Scikit-learn.

---

# Slide 4: Core Concepts: Series & DataFrame

*   **Series:** A one-dimensional labeled array, like a single column in a spreadsheet.
    ```python
    import pandas as pd
    s = pd.Series([1, 3, 5, 7, 9])
    ```
*   **DataFrame:** A two-dimensional labeled data structure with columns of potentially different types, like a whole spreadsheet or an SQL table. It's the most commonly used Pandas object.

---

# Slide 5: Creating a DataFrame

You can create a DataFrame from many data types, like a dictionary.

```python
import pandas as pd

data = {
    'Apples': [35, 41],
    'Bananas': [21, 34]
}
df = pd.DataFrame(data)
print(df)
```

**Output:**
```
   Apples  Bananas
0      35       21
1      41       34
```

---

# Slide 6: Reading Data from a File

Reading data from a CSV (Comma-Separated Values) file is a breeze.

```python
import pandas as pd

# Assuming you have a file named 'sales.csv'
# with columns 'Product' and 'Revenue'
df = pd.read_csv('sales.csv')
```

Pandas also supports many other file formats:
*   `pd.read_excel()`
*   `pd.read_sql()`
*   `pd.read_json()`
*   ...and more!

---

# Slide 7: Viewing Your Data

Once your data is loaded, you'll want to inspect it.

*   **`df.head()`**: View the first 5 rows.
*   **`df.tail()`**: View the last 5 rows.
*   **`df.info()`**: Get a concise summary of the DataFrame (column types, non-null values, memory usage).
*   **`df.shape`**: See the dimensions of the DataFrame (rows, columns).

---

# Slide 8: Selecting Data

You can select data in various ways:

*   **Select a column:**
    ```python
    df['ColumnName']
    ```
*   **Select a row by label (`.loc`):**
    ```python
    df.loc[rowIndex]
    ```
*   **Select a row by position (`.iloc`):**
    ```python
    df.iloc[0] # Selects the first row
    ```
*   **Slicing:**
    ```python
    df[['Column1', 'Column2']] # Select multiple columns
    df.iloc[0:5] # Select first 5 rows
    ```

---

# Slide 9: Basic Data Analysis

Pandas makes it easy to get a quick overview of your data's statistics.

*   **`df.describe()`**: Generates descriptive statistics for numerical columns (count, mean, std, min, max, etc.).
*   **`df['Column'].mean()`**: Calculate the mean of a specific column.
*   **`df['Column'].value_counts()`**: Count unique values in a column.

---

# Slide 10: Filtering Data

Select subsets of data based on conditions.

**Example:** Find all sales where revenue is greater than 1000.
```python
# df['Revenue'] > 1000 returns a Series of True/False values
high_revenue = df[df['Revenue'] > 1000]
```

You can combine multiple conditions using `&` (and) and `|` (or).
```python
# Revenue > 1000 AND Product is 'Laptops'
laptops = df[(df['Revenue'] > 1000) & (df['Product'] == 'Laptops')]
```

---

# Slide 11: Handling Missing Data

Real-world data is often incomplete.

*   **`df.isnull()`**: Creates a DataFrame of boolean values indicating if a cell is missing (`NaN`).
*   **`df.isnull().sum()`**: Quickly count missing values in each column.
*   **`df.dropna()`**: Drop rows with any missing values.
*   **`df.fillna(value)`**: Fill missing values with a specific value (e.g., 0 or the column mean).

---

# Slide 12: Conclusion & Next Steps

*   **Today we covered:**
    *   What Pandas is and why it's useful.
    *   The core `Series` and `DataFrame` objects.
    *   How to read, view, select, and filter data.
    *   Basic analysis and handling of missing data.

*   **Where to go from here?**
    *   **Official Pandas Documentation:** The best resource for in-depth information.
    *   **Online Tutorials:** Kaggle, DataCamp, and freeCodeCamp have great hands-on tutorials.
    *   **Practice!** Grab a dataset and start exploring.
