# TaskVine Quickstart

In this exercise, one Python program starts a TaskVine manager, submits five tasks, and starts a local worker through a TaskVine factory.

The prepared program submits five word-count tasks. Each task runs the Linux
tools `grep` and `wc` to search for a different word in the same copy of
*War and Peace*. TaskVine uses `curl` to retrieve the text from a
[Project Gutenberg mirror](https://onlinebooks.library.upenn.edu/webbin/gutbook/lookup?num=2600).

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

The program prints the manager's port, submits five tasks, and starts the local
factory. The tasks may finish in a different order from the order in which they
were submitted.

You should finish with:

```text
Quickstart complete: 5 of 5 tasks succeeded.
```

The manager declared one remote file, attached it to five tasks, and captured the standard output from each Linux command.

## 3. Connect the code to the execution model

The essential task definition is:

```python
task = vine.Task(f"grep -i {keyword} warandpeace.txt | wc")
task.add_input(shared_text, "warandpeace.txt")
task.set_cores(1)
manager.submit(task)
```

`vine.Task` receives a command line. When a worker runs this task, TaskVine creates a private sandbox, makes the declared input available as `warandpeace.txt`, and executes the `grep` and `wc` pipeline there.

### Define the local worker

After submitting the tasks, the program configures the factory to maintain one
local worker.

```python
factory = vine.Factory("local", manager=manager)
factory.min_workers = 1
factory.max_workers = 1
factory.timeout = 60
```

### Start the factory and collect results

```python
with factory:
    while not manager.empty():
        completed = manager.wait(5)
        if completed and completed.successful():
            print(completed.output)
```

Entering `with factory:` starts the factory. The manager captures each
command's standard output as `completed.output`. The factory stops when the
program leaves the block. To interrupt the exercise, press `Ctrl+C` in the
terminal where you ran the program.

## What you have learned

- A TaskVine manager defines and coordinates work.
- A worker supplies execution resources. The local factory starts and manages that worker.
- `vine.Task` describes a Unix command line.
- Declared files are mapped into private task sandboxes.
- Task results may complete in a different order from submission.

## TaskVine hands-on navigation

- See how to [run a factory in a separate terminal](index.md#run-the-factory-separately).
- Continue to [Matrix Multiplication with TaskVine](matrix.md).
- Preview [MobileNet Batch Inference](mobilenet.md).
