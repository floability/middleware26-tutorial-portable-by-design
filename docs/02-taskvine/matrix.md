# Matrix Multiplication with TaskVine

The quickstart used `vine.Task` to execute a Linux command. This exercise
introduces `vine.PythonTask`, which executes a Python function with Python
arguments and returns the function's value as `task.output`.

The first two PythonTasks multiply pairs of matrices stored as CSV files. A
third task multiplies their results to compute `(A × B) × (C × D)`. Each
task reads declared inputs in its worker sandbox and writes a CSV result.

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

Use the active `tutorial-env` for the tutorial. The example directory also
contains a standalone `environment.yml` for running the example separately.

| Dependency | Purpose |
| --- | --- |
| Python | Runs the manager and the function on workers. |
| TaskVine (`ndcctools`) | Provides the manager, PythonTask, worker, and factory. |
| `cloudpickle` | Serializes the Python function, its arguments, and its return value. |
| NumPy | Reads, multiplies, and writes the CSV matrices. |

A PythonTask serializes Python code and values; it does not automatically
install imported third-party libraries. Because `multiply_matrix_files`
imports NumPy, NumPy must be available in the worker's Python environment.
The Python program starts the local factory and its workers from the active
`tutorial-env`, so they use the same dependencies.

Confirm the important imports:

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

## 5. Read the code

### Define the local workers

```python
factory = vine.Factory(manager=manager, batch_type="local", min_workers=1, max_workers=2, timeout=60)
```

The factory can start a second local worker so the first two tasks can run
in parallel.

### Follow the file dependencies

Each `PythonTask` calls `multiply_matrix_files` in its worker sandbox.
The names in `add_input` and `add_output` match the filenames passed to that
function. The temporary file handles connect the two producer tasks to the
final task.

```python
result_ab = manager.declare_temp()
result_cd = manager.declare_temp()

task_ab.add_output(result_ab, "result.csv")
task_cd.add_output(result_cd, "result.csv")
task_abcd.add_input(result_ab, "result-ab.csv")
task_abcd.add_input(result_cd, "result-cd.csv")
```

These dependencies form a directed acyclic graph (DAG). The manager submits
all three tasks before collecting results in one `as_completed(pbar=True)`
loop. TaskVine keeps the temporary CSVs on workers and schedules the final
task once both are available.

## Further reading

- [TaskVine documentation](https://cctools.readthedocs.io/en/stable/taskvine/)
- [Python Tasks](https://cctools.readthedocs.io/en/stable/taskvine/#python-tasks)
- [TaskVine Factory manual](https://cctools.readthedocs.io/en/stable/man_pages/vine_factory/)

## TaskVine hands-on navigation

- Return to the [TaskVine overview and exercises](index.md).
- Review the [TaskVine Quickstart](quickstart.md).

[**Continue to MobileNet Batch Inference →**](mobilenet.md)
