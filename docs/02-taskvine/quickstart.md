# TaskVine Quickstart

One Python program starts a TaskVine manager and a local worker through a
TaskVine factory. By default, it submits 50 tasks. Each task sleeps for one
second and prints `Hello TaskVine`, its sequence number, and the current time.

This quickstart uses `vine.Task`, TaskVine's standard command-task interface. A standard task describes a Unix command line. The later matrix exercises use `vine.PythonTask` to execute Python functions instead.

## Before you begin

Complete [Access and Setup](../01-access-and-setup/index.md) before starting. Both setup routes place the repository at `~/tutorial`.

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

## 1. Enter the quickstart directory

```bash
cd ~/tutorial/examples/taskvine/quickstart
ls
```

You should see at least:

```text
README.md  taskvine-quickstart.py
```

After a previous run, you may also see generated directories such as
`vine-run-info`. This is normal.

## 2. Run the quickstart

```bash
python taskvine-quickstart.py
```

TaskVine generates the manager name from `shortname="quickstart"`. The program
prints that name and the listening port, starts the local factory, and submits
50 tasks. A progress bar tracks completion as results arrive. The program
prints each task's result and ends with the following line when all tasks succeed.

```text
All tasks complete: 50 of 50 successful.
```

Pass a task count to try a shorter run.

```bash
python taskvine-quickstart.py 5
```

## 3. Connect the code to the execution model

### Define the local worker

```python
factory = vine.Factory(manager=manager, batch_type="local", workers=1)
```

`workers=1` sets both the minimum and maximum worker count to one.

### Submit tasks and collect results

```python
with factory:
    for value in range(0, ntasks):
        task = vine.Task(f"sleep 1; echo Hello TaskVine {value} at $(date +%T)")
        task.set_cores(1)
        manager.submit(task)

    for task in manager.as_completed(pbar=True):
        output = (task.output or "").rstrip("\n")
        if task.successful():
            print(f"Task {task.id} success output: {output}")
```

Entering `with factory:` starts the worker factory. Each task requests one
core and runs the shell command in its own sandbox. The
`as_completed(pbar=True)` iterator displays progress and yields tasks in
completion order. The manager captures each command’s standard output as
`task.output`. Leaving the block stops the factory. Press `Ctrl+C` in the
same terminal to interrupt the exercise.

## What you have learned

- A TaskVine manager defines and coordinates work.
- A worker supplies execution resources. The local factory starts and manages that worker.
- `vine.Task` describes a Unix command line.
- Workers run each command in a private task sandbox.
- Task results may complete in a different order from submission.

## TaskVine hands-on navigation

- See how to [run a factory in a separate terminal](index.md#run-the-factory-separately).
- Continue to [Matrix Multiplication with TaskVine](matrix.md).
- Preview [MobileNet Batch Inference](mobilenet.md).
