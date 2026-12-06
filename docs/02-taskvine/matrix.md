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

```bash
echo "${CONDA_PREFIX:-No Conda environment is active}"
```

The path should end in `/tutorial-env`. If it does not, activate the tutorial
environment using the command for your setup:

<span class="tutorial-route-label tutorial-route--live">Live tutorial</span>

```bash
source /opt/tutorial/activate.sh
```

<span class="tutorial-route-label tutorial-route--self-managed">Self-managed</span>

```bash
conda activate tutorial-env
```

**Continue with either setup**

## 1. Enter the example directory

```bash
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

```bash
python -c "import cloudpickle, numpy; import ndcctools.taskvine; print('PythonTask environment: OK')"
```

## 3. Run the example

In your current terminal, run:

```bash
python matrix-files.py
```

The program starts the manager and launches local workers through a TaskVine
factory. It submits all three tasks up front. The first two can run in
parallel, and TaskVine schedules the third once both input CSVs are available.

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

```bash
cat outputs/result-abcd.csv
```

The Python program stops the factory when it has collected the results. If you
need to interrupt the exercise, press `Ctrl+C` in the same terminal.

## 5. Connect the code to the execution model

The full program is `matrix-files.py`. The sections below isolate the important
TaskVine concepts.

### Define the worker function

```python
def multiply_matrix_files(input_a, input_b, output):
    import numpy as np

    matrix_a = np.loadtxt(input_a, delimiter=",")
    matrix_b = np.loadtxt(input_b, delimiter=",")
    result = np.matmul(matrix_a, matrix_b)
    np.savetxt(output, result, delimiter=",", fmt="%g")
    return result.tolist()
```

The worker function contains every step it needs: importing NumPy, loading both
inputs, multiplying them, writing the output, and returning the result. NumPy
is an external dependency, so it must be available in the environment used by
the manager and workers.

### Create the manager

```python
manager = vine.Manager(port=0, shortname="matrix-files")
print(f"TaskVine manager {manager.name} listening on port {manager.port}")
```

Port `0` selects an available port. TaskVine generates the manager name from
`shortname`.

### Declare inputs, intermediate files, and the final output

```python
matrix_a = manager.declare_file(str(DATA_DIR / "matrix-a.csv"))
matrix_b = manager.declare_file(str(DATA_DIR / "matrix-b.csv"))
result_ab = manager.declare_temp()
result_cd = manager.declare_temp()
result_abcd = manager.declare_file(str(OUTPUT_DIR / "result-abcd.csv"))
```

The input declarations identify existing files on the manager. The
`declare_temp()` calls create file handles for the first two products.
TaskVine keeps those CSVs on workers and makes them available to the final
task. It saves the final CSV at `outputs/result-abcd.csv`.

### Define the local workers

```python
factory = vine.Factory(manager=manager, batch_type="local", min_workers=1, max_workers=2, timeout=60)
```

The factory connects to the manager on the same machine and maintains one or
two workers, with a 60-second worker idle timeout.

### Attach files using sandbox names

Prepare and submit each task inside the `with factory:` block.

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
task_ab.set_tag("A x B")
task_ab.set_cores(1)
manager.submit(task_ab)
```

Every task executes in a private worker sandbox. The remote names passed to
`add_input` and `add_output` must match the filenames used by the Python
function.

TaskVine stages the two inputs and runs `multiply_matrix_files` in the
sandbox. The resulting CSV becomes the temporary file `result_ab`. The
function also returns the matrix values separately as `completed.output`.

### Connect tasks through their files

```python
task_abcd = vine.PythonTask(
    multiply_matrix_files,
    "result-ab.csv",
    "result-cd.csv",
    "result.csv",
)
task_abcd.add_input(result_ab, "result-ab.csv")
task_abcd.add_input(result_cd, "result-cd.csv")
task_abcd.add_output(result_abcd, "result.csv")
task_abcd.set_cores(1)
manager.submit(task_abcd)
```

The final task uses the same `result_ab` and `result_cd` file objects that
the first two tasks declare as outputs. These two file dependencies form a
directed acyclic graph (DAG). TaskVine uses the graph to decide when the final
task can run.

### Collect returned Python values

After submitting all three tasks, the program uses one
`manager.as_completed(pbar=True)` loop to show progress and check each result.
Leaving the `with factory:` block stops the factory.

The Quickstart reads captured command output from `task.output`. In this
PythonTask example, `completed.output` contains the value returned by
`multiply_matrix_files`.

## Task versus PythonTask

| `vine.Task` | `vine.PythonTask` |
| --- | --- |
| Executes a Unix command line | Executes a Python function |
| Quickstart runs `sleep` and `echo` | Matrix example runs `multiply_matrix_files` |
| Standard output is command text | Output is the function's Python return value |
| Useful for commands, scripts, and executables | Useful for Python-native computation |
| Input and output files may be attached | Inherits Task file and resource methods |

Both task types are submitted with `manager.submit`, scheduled on workers, and
returned through `manager.as_completed`.

## Further reading

- [TaskVine documentation](https://cctools.readthedocs.io/en/stable/taskvine/)
- [Python Tasks](https://cctools.readthedocs.io/en/stable/taskvine/#python-tasks)
- [TaskVine Factory manual](https://cctools.readthedocs.io/en/stable/man_pages/vine_factory/)

## TaskVine hands-on navigation

- Return to the [TaskVine overview and exercises](index.md).
- Review the [TaskVine Quickstart](quickstart.md).
- Continue to [MobileNet Batch Inference](mobilenet.md).
