# TaskVine

TaskVine distributes tasks across workers. A TaskVine application starts a
manager, submits tasks and their input files, and collects completed results.
Workers connect to the manager and run those tasks in isolated sandboxes.

## How TaskVine works

```text
Application → Manager → Workers → Results
```

1. The application starts a manager.
2. The application defines files and submits tasks.
3. Workers connect and request ready tasks.
4. Each worker stages the required files and runs the task.
5. The manager returns completed results to the application.

Workers may join or leave while the application is running. On an HPC system,
the batch scheduler provides the worker processes, while TaskVine schedules the
application's tasks across them.

The standalone examples use TaskVine 7.17.7. Each program configures its local
workers with `vine.Factory` and shows task progress with
`manager.as_completed(pbar=True)`. The factory stops when the program leaves
its `with factory:` block. In the Floability exercises,
[Floability handles worker allocation](../04-floability/index.md) based on the
backpack's compute configuration.

For a complete introduction and API reference, see the
[official TaskVine documentation](https://cctools.readthedocs.io/en/stable/taskvine/).

## Hands-on exercises

Complete the exercises in order:

1. [**TaskVine Quickstart**](quickstart.md) — start a manager and a local factory, run
   50 hello-world tasks, and collect their output.
2. [**Matrix Multiplication**](matrix.md) — run Python functions with
   `PythonTask` and declared input files.
3. [**MobileNet Batch Inference**](mobilenet.md) — compare ordinary
   PythonTasks with a persistent Function Library.

The Quickstart also confirms that your tutorial account and TaskVine
installation are ready.

[**Start with the TaskVine Quickstart →**](quickstart.md)

## Run the factory separately

Run the factory as its own process when you want to manage worker resources
independently of the application, for example when submitting workers through
a cluster scheduler. The following demo uses two terminals on the same Linux
host. Activate `tutorial-env` in both.

In the first terminal, run a manager that submits one task and waits for a
worker:

``` { .bash .copy }
python - <<'PY'
import ndcctools.taskvine as vine

manager = vine.Manager(port=0, shortname="separate-factory")
print(f"TaskVine manager {manager.name} listening on port {manager.port}", flush=True)

task = vine.Task("echo Hello from a worker")
task.set_cores(1)
manager.submit(task)

for completed in manager.as_completed(pbar=True):
    if not completed.successful():
        raise RuntimeError(f"Task failed with result {completed.result}")
    print(completed.output.strip())
PY
```

In the second terminal, enter the port printed by the manager and start the
factory:

``` { .bash .copy }
read -r -p "Manager port: " manager_port
vine_factory -T local --min-workers=1 --max-workers=1 --timeout=60 \
  --scratch-dir "$(mktemp -d)" localhost "$manager_port"
```

The factory starts a worker, and the first terminal prints
`Hello from a worker`. Press `Ctrl+C` in the second terminal to stop the
factory. For a factory running on another host, use a manager hostname that
the workers can reach. The
[factory command reference](https://cctools.readthedocs.io/en/stable/man_pages/vine_factory/)
lists the available batch systems and resource options.
