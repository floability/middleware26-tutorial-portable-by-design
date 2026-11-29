# File-Based Matrix Multiplication with PythonTask

This example uses two PythonTasks to read declared CSV inputs from worker
sandboxes, multiply the matrices with NumPy, and write declared CSV outputs for
TaskVine to return.

Run `python matrix-files.py` from the activated tutorial environment. The
program starts and stops the local TaskVine factory automatically.

Follow the complete participant instructions in [Matrix Multiplication with TaskVine](../../../docs/02-taskvine/matrix.md).

The four input matrices form two manually submitted tasks:

```text
matrix-a.csv × matrix-b.csv → outputs/result-ab.csv
matrix-c.csv × matrix-d.csv → outputs/result-cd.csv
```
