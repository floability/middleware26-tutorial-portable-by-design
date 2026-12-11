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

## 3. Read the code

`vine.Manager(port=0, shortname="quickstart")` picks an available port and
generates a manager name from `quickstart`.

### Define the local worker

```python
factory = vine.Factory(manager=manager, batch_type="local", workers=1)
```

The `with factory:` block starts one local worker and stops the factory on
exit.

### Submit tasks and collect results

`manager.submit(task)` queues a `vine.Task` that runs a shell command in a
worker sandbox. `task.set_cores(1)` requests one core.
`manager.as_completed(pbar=True)` shows progress and yields tasks as they
finish. The command's standard output is available as `task.output`.

## TaskVine hands-on navigation

- See how to [run a factory in a separate terminal](https://github.com/floability/middleware26-tutorial-portable-by-design/blob/main/examples/taskvine/README.md#run-the-factory-separately).
- Preview [MobileNet Batch Inference](mobilenet.md).

[**Continue to Matrix Multiplication with TaskVine →**](matrix.md)
