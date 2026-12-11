# TaskVine Quickstart

This program submits 50 tasks to one local worker. Each task sleeps for one
second and prints `Hello TaskVine`, its sequence number, and the current time.

## Before you begin

Complete [Access and Setup](../01-access-and-setup/index.md) before starting. Both setup routes place the repository at `~/tutorial`.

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

## 1. Enter the quickstart directory

``` { .bash .copy }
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

``` { .bash .copy }
python taskvine-quickstart.py
```

A successful run ends with this summary.

```text
All tasks complete: 50 of 50 successful.
```

## How the Quickstart works

### Create the manager

The script sets `ntasks` to 50 for the default run and creates the manager
that will schedule those tasks.

```python
manager = vine.Manager(port=0, shortname="quickstart")
print(f"TaskVine manager {manager.name} listening on port {manager.port}")
```

`port=0` selects an available port. TaskVine generates the manager's name
from `shortname`, and the program prints the name and port.

### Start the inline factory

```python
factory = vine.Factory(manager=manager, batch_type="local", workers=1)
```

This configures an inline factory to manage one local worker. Entering
`with factory:` starts the factory, and leaving the block stops it.
With a standalone manager, you can also
[run `vine_factory` in a separate terminal](index.md#start-a-factory).

### Submit the tasks

Inside the factory block, the program creates and submits one task per
sequence number.

```python
for value in range(0, ntasks):
    task = vine.Task(f"sleep 1; echo Hello TaskVine {value} at $(date +%T)")
    task.set_cores(1)
    manager.submit(task)
```

Each task requests one core. In its sandbox, it waits one second and prints a
greeting with its sequence number and the time. `manager.submit(task)` queues
the task for a worker.

### Collect the results

`manager.as_completed(pbar=True)` displays a progress bar and yields tasks as
they finish. The program reads each command’s standard output from
`task.output` and counts tasks for which `task.successful()` is true.
It reports the exit code for a failed command or the TaskVine result for an
incomplete task. After the factory stops, the final `print` reports how many
of the submitted tasks succeeded.

## TaskVine hands-on navigation

- Preview [MobileNet Batch Inference](mobilenet.md).

[**Continue to Matrix Multiplication with TaskVine →**](matrix.md)
