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

`multiply_matrix_files` loads two CSVs with NumPy, multiplies the matrices,
and saves the result to another CSV. It also returns the result as a Python
list.

### Create the manager and declare files

```python
manager = vine.Manager(port=0, shortname="matrix-files")
```

As in the Quickstart, TaskVine picks an available port and generates the
manager name from `shortname`. The manager uses `declare_file()` for the
input CSVs and the final output, and `declare_temp()` for the two
intermediate CSVs.

### Start the inline factory

```python
factory = vine.Factory(manager=manager, batch_type="local", min_workers=1, max_workers=2, timeout=60)
```

The `with factory:` block runs an inline factory that manages one or two
local workers. With two workers, the first two tasks can run in parallel.
With a standalone manager, you can also
[run `vine_factory` in a separate terminal](index.md#start-a-factory) using
the full name printed by the manager.

### Submit tasks with file dependencies

Each `PythonTask` calls `multiply_matrix_files` in its worker sandbox.
The names in `add_input` and `add_output` match the filenames passed to that
function. The first two tasks attach their results as temporary outputs.
The final task uses those same file handles as inputs.

```python
result_ab = manager.declare_temp()
result_cd = manager.declare_temp()

task_ab.add_output(result_ab, "result.csv")
task_cd.add_output(result_cd, "result.csv")
task_abcd.add_input(result_ab, "result-ab.csv")
task_abcd.add_input(result_cd, "result-cd.csv")
```

These dependencies form a directed acyclic graph (DAG). TaskVine keeps the
temporary CSVs on workers and schedules the final task once both are available.

### Collect the results

The manager submits all three tasks and then collects them in a single
`as_completed(pbar=True)` loop. The loop shows progress, checks for failures,
and prints the Python list returned by each task from `completed.output`.
TaskVine copies the final task's CSV to `outputs/result-abcd.csv`.

## Further reading

- [TaskVine documentation](https://cctools.readthedocs.io/en/stable/taskvine/)
- [Python Tasks](https://cctools.readthedocs.io/en/stable/taskvine/#python-tasks)
- [TaskVine Factory manual](https://cctools.readthedocs.io/en/stable/man_pages/vine_factory/)

## TaskVine hands-on navigation

- Return to the [TaskVine overview and exercises](index.md).
- Review the [TaskVine Quickstart](quickstart.md).

[**Continue to MobileNet Batch Inference →**](mobilenet.md)
