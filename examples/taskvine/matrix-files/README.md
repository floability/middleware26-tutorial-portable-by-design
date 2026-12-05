# File-Based Matrix Multiplication with PythonTask

The first two PythonTasks multiply pairs of CSV matrices with NumPy. The
third task takes those two result files as inputs and multiplies them.

Run `python matrix-files.py` from the activated tutorial environment. The
program starts and stops the local TaskVine factory automatically.

Follow the complete participant instructions in [Matrix Multiplication with TaskVine](../../../docs/02-taskvine/matrix.md).

The program submits all three tasks before collecting results. TaskVine uses
the two `declare_temp()` files to run the third task once both inputs exist.
The intermediate CSVs stay on workers.

```text
matrix-a.csv × matrix-b.csv → result-ab.csv (temporary)
matrix-c.csv × matrix-d.csv → result-cd.csv (temporary)
result-ab.csv × result-cd.csv → outputs/result-abcd.csv
```
