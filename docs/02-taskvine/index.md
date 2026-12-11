# TaskVine

[TaskVine documentation](https://cctools.readthedocs.io/en/stable/taskvine/) · [Example source files](https://github.com/floability/middleware26-tutorial-portable-by-design/tree/main/examples/taskvine)

## TaskVine concepts

- **Task** defines a shell command or Python function to run, along with its files and resource requirements.
- **Manager** schedules tasks and collects their results.
- **Worker** runs tasks in isolated sandboxes.
- **Factory** starts and manages workers for the manager.

### Start a factory

The examples define the factory in Python. Entering `with factory:` starts the
factory, and leaving the block stops it.

```python
factory = vine.Factory(manager=manager, batch_type="local", workers=1)
```

With a standalone manager running, start `vine_factory` in a second terminal
on the same machine. Replace `<MANAGER_PORT>` with the port printed by the manager.

```bash
vine_factory -T local --min-workers=1 --max-workers=1 localhost <MANAGER_PORT>
```

[See the full two-terminal example](https://github.com/floability/middleware26-tutorial-portable-by-design/blob/main/examples/taskvine/README.md#run-the-factory-separately).

## Examples

After the quickstart, try these exercises.

- [Matrix Multiplication](matrix.md) uses Python tasks linked by file dependencies.
- [MobileNet Batch Inference](mobilenet.md) compares Python tasks with a persistent Function Library.

[**Start with the TaskVine Quickstart →**](quickstart.md)
