# TaskVine examples

Each TaskVine exercise has its own directory containing the runnable files and a short README.

Run each program in one terminal from the activated tutorial environment. The
program starts and stops a local factory. You can also [run the factory separately](#run-the-factory-separately).

- [TaskVine Quickstart](quickstart/README.md) — use standard `vine.Task` objects to run 50 hello-world tasks and track their progress.
- [Matrix Multiplication with PythonTask](matrix-basic/README.md) — run a Python function with four hardcoded matrices and two manually submitted PythonTasks.
- [File-Based Matrix Multiplication](matrix-files/README.md) — extend the PythonTask example with declared CSV inputs and outputs.
- [MobileNet Batch Inference](mobilenet-batch-inference/README.md) — compare ordinary PythonTasks with persistent Function Calls using the same image-classification application.

## Run the factory separately

Run the factory as its own process when you want to manage worker resources
independently of the application, for example when submitting workers through
a cluster scheduler. The following demo uses two terminals on the same Linux
host. Activate `tutorial-env` in both.

In the first terminal, run a manager that submits one task and waits for a
worker:

```bash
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

```bash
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
