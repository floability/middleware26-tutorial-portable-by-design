# Matrix Multiplication with TaskVine

The quickstart used `vine.Task` to execute a Linux command. This exercise
introduces `vine.PythonTask`, which executes a Python function with Python
arguments and returns the function's value as `task.output`.

The application multiplies two pairs of matrices stored as CSV files. Each
PythonTask reads declared input files from its worker sandbox and writes a
declared output file for TaskVine to return.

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

The example includes a standalone `environment.yml`. You do not need to create
another environment during this tutorial because `tutorial-env` already
contains these packages:

```yaml
dependencies:
  - python=3.11
  - ndcctools=7.17.1
  - cloudpickle=3.1.2
  - numpy=2.4.3
```

Each dependency has a purpose:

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
factory. The two tasks may finish in either order.

## 4. Inspect the results

You should finish with output similar to:

```text
Completed A x B on <WORKER_ADDRESS>: [[19.0, 22.0], [43.0, 50.0]]
Completed C x D on <WORKER_ADDRESS>: [[6.0, 2.0], [8.0, 4.0]]

File-based PythonTask matrix multiplication complete.
Outputs: outputs/result-ab.csv and outputs/result-cd.csv
```

Inspect the returned files:

```bash
cat outputs/result-ab.csv
cat outputs/result-cd.csv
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
manager = vine.Manager(port=0)
```

Port `0` selects an available port.

### Declare manager-side files

```python
matrix_a = manager.declare_file(str(DATA_DIR / "matrix-a.csv"))
matrix_b = manager.declare_file(str(DATA_DIR / "matrix-b.csv"))
result_ab = manager.declare_file(str(OUTPUT_DIR / "result-ab.csv"))
```

Files are declared before tasks consume or produce them. The input declarations
identify existing manager-side files. The output declaration identifies where
TaskVine should materialize a returned file.

### Attach files using sandbox names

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

TaskVine transfers the two inputs into the sandbox, executes
`multiply_matrix_files`, retrieves `result.csv`, and materializes it as
`outputs/result-ab.csv` on the manager side. The returned matrix remains
available separately as the PythonTask's `completed.output` value.

### Define the local workers

After submitting the tasks, configure the workers that will run them.

```python
factory = vine.Factory("local", manager=manager)
factory.min_workers = 1
factory.max_workers = 2
factory.timeout = 60
```

The factory connects to the manager on the same machine. These settings tell
it to maintain one or two workers with a 60-second worker idle timeout.

### Run the factory and collect returned Python values

```python
with factory:
    while not manager.empty():
        completed = manager.wait(5)
        if not completed:
            continue

        result = completed.output
```

Entering the `with factory:` block starts the factory. Inside the block,
`wait(5)` returns a completed task or returns nothing after five seconds. The
application continues waiting while submitted tasks remain. Leaving the block
stops the factory, including when a task raises an error.

Unlike the quickstart's command task, `completed.output` is not captured
command-line text. For a PythonTask, it is the value returned by
`multiply_matrix_files`.

## Task versus PythonTask

| `vine.Task` | `vine.PythonTask` |
| --- | --- |
| Executes a Unix command line | Executes a Python function |
| Quickstart runs `grep` and `wc` | Matrix example runs `multiply_matrix_files` |
| Standard output is command text | Output is the function's Python return value |
| Useful for commands, scripts, and executables | Useful for Python-native computation |
| Input and output files may be attached | Inherits Task file and resource methods |

Both task types are submitted with `manager.submit`, scheduled on workers, and
returned through `manager.wait`.

## Further reading

- [TaskVine documentation](https://cctools.readthedocs.io/en/stable/taskvine/)
- [Python Tasks](https://cctools.readthedocs.io/en/stable/taskvine/#python-tasks)
- [TaskVine Factory manual](https://cctools.readthedocs.io/en/stable/man_pages/vine_factory/)

## TaskVine hands-on navigation

- Return to the [TaskVine overview and exercises](index.md).
- Review the [TaskVine Quickstart](quickstart.md).
- Continue to [MobileNet Batch Inference](mobilenet.md).
