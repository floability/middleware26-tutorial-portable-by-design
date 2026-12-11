# Matrix Multiplication with TaskVine

This example uses `vine.PythonTask` to multiply matrices stored in CSV files.
Two tasks compute `A × B` and `C × D`, and a third multiplies those results.

## Before you begin

Complete [Access and Setup](../01-access-and-setup/index.md) before starting.
Both setup routes place the repository at `~/tutorial` and provide the matrix
dependencies in `tutorial-env`.

Check which Conda environment is active:

``` { .bash .copy }
echo "${CONDA_PREFIX:-No Conda environment is active}"
```

The path should end in `/tutorial-env`. If it does not, activate the tutorial
environment using the command for your setup:

<span class="tutorial-route-label tutorial-route--live">Live tutorial</span>

``` { .bash .copy }
source /opt/tutorial/activate.sh
```

<span class="tutorial-route-label tutorial-route--self-managed">Self-managed</span>

``` { .bash .copy }
conda activate tutorial-env
```

**Continue with either setup**

## 1. Enter the example directory

``` { .bash .copy }
cd ~/tutorial/examples/taskvine/matrix-files
ls
```

You should see at least:

```text
README.md  data  environment.yml  matrix-files.py
```

After a previous run, you may also see generated directories such as
`vine-run-info` or `outputs`. This is normal.

## 2. Check the matrix dependencies

TaskVine uses `cloudpickle` to send the Python function and its arguments
to a worker. The worker needs NumPy to run the function. The local workers
use the active `tutorial-env`. Check the imports before running the example.

``` { .bash .copy }
python -c "import cloudpickle, numpy; import ndcctools.taskvine; print('PythonTask environment: OK')"
```

## 3. Run the example

In your current terminal, run:

``` { .bash .copy }
python matrix-files.py
```

## 4. Inspect the results

You should finish with output similar to:

```text
Completed A x B on <WORKER_ADDRESS>: [[19.0, 22.0], [43.0, 50.0]]
Completed C x D on <WORKER_ADDRESS>: [[6.0, 2.0], [8.0, 4.0]]
Completed (A x B) x (C x D) on <WORKER_ADDRESS>: [[290.0, 126.0], [658.0, 286.0]]

File-based PythonTask matrix multiplication complete.
Output: outputs/result-abcd.csv
```

Inspect the final CSV:

``` { .bash .copy }
cat outputs/result-abcd.csv
```

## How the matrix example works

### Define the worker function

Each `vine.PythonTask` runs this Python function in its worker sandbox. It
reads two matrices, writes their product to a CSV, and returns the product
as a Python list.

```python
def multiply_matrix_files(input_a, input_b, output):
    import numpy as np

    matrix_a = np.loadtxt(input_a, delimiter=",")
    matrix_b = np.loadtxt(input_b, delimiter=",")
    result = np.matmul(matrix_a, matrix_b)
    np.savetxt(output, result, delimiter=",", fmt="%g")
    return result.tolist()
```

### Create the manager

```python
manager = vine.Manager(port=0, shortname="matrix-files")
```

In `main()`, `port=0` lets TaskVine choose an available port. It appends your
username and a random eight-character hexadecimal suffix to `shortname`.
For example, the printed manager name could be `matrix-files-user06-a1b2c3d4`.
[Manager source](https://github.com/cooperative-computing-lab/cctools/blob/release/7.17.7/taskvine/src/bindings/python3/ndcctools/taskvine/manager.py#L170-L179)

### Declare the files

```python
matrix_a = manager.declare_file(str(DATA_DIR / "matrix-a.csv"))
matrix_b = manager.declare_file(str(DATA_DIR / "matrix-b.csv"))
matrix_c = manager.declare_file(str(DATA_DIR / "matrix-c.csv"))
matrix_d = manager.declare_file(str(DATA_DIR / "matrix-d.csv"))
result_ab = manager.declare_temp()
result_cd = manager.declare_temp()
result_abcd = manager.declare_file(str(OUTPUT_DIR / "result-abcd.csv"))
```

`declare_file()` tells the manager where to find the four inputs and where
to save the final CSV. `declare_temp()` gives the manager a file handle for
each intermediate result. The first two tasks create those CSVs on workers.
TaskVine keeps them in the worker cluster for later tasks and deletes them
when they are no longer needed. [TaskVine file declarations](https://cctools.readthedocs.io/en/stable/taskvine/#declaring-files)

### Start the inline factory

```python
factory = vine.Factory(manager=manager, batch_type="local", min_workers=1, max_workers=2, timeout=60)
```

The `with factory:` block runs an inline factory that manages one or two
local workers. With two workers, the first two tasks can run in parallel.
With a standalone manager, you can also
[run `vine_factory` in a separate terminal](index.md#start-a-factory) using
the full name printed by the manager.

### Attach files to tasks

`add_input()` and `add_output()` assign each declared file a name inside the
task's sandbox. Those names match the arguments passed to the function.
For the first task, the worker reads `matrix-a.csv` and `matrix-b.csv`, then
writes `result.csv` to the file tracked by `result_ab`.

```python
task_ab = vine.PythonTask(
    multiply_matrix_files,
    "matrix-a.csv",
    "matrix-b.csv",
    "result.csv",
)
task_ab.add_input(matrix_a, "matrix-a.csv")
task_ab.add_input(matrix_b, "matrix-b.csv")
task_ab.add_output(result_ab, "result.csv")
```

The final task takes `result_ab` and `result_cd` as inputs under its own
sandbox names. The shared file handles tell TaskVine to wait for both
products before scheduling the final multiplication. These dependencies form
a directed acyclic graph (DAG).

```python
task_abcd.add_input(result_ab, "result-ab.csv")
task_abcd.add_input(result_cd, "result-cd.csv")
task_abcd.add_output(result_abcd, "result.csv")
```

### Collect the results

The manager submits all three tasks before collecting results in a single
`as_completed(pbar=True)` loop. The loop shows progress, checks for failures,
and prints the Python list returned by each task from `completed.output`.
TaskVine saves the final CSV as `outputs/result-abcd.csv` on the manager.

## Further reading

- [TaskVine documentation](https://cctools.readthedocs.io/en/stable/taskvine/)
- [Python Tasks](https://cctools.readthedocs.io/en/stable/taskvine/#python-tasks)
- [TaskVine Factory manual](https://cctools.readthedocs.io/en/stable/man_pages/vine_factory/)

## TaskVine hands-on navigation

- Return to the [TaskVine overview and exercises](index.md).
- Review the [TaskVine Quickstart](quickstart.md).

[**Continue to MobileNet Batch Inference →**](mobilenet.md)
