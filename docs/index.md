# Portable by Design

## Deploying Notebook-based Scientific Workflows Across HPC Clusters

In this three-hour hands-on tutorial at Middleware 2026, you’ll run distributed
tasks with **TaskVine**, capture and repeat workflows with **Sciunit**, and
package notebook workflows for portable deployment with **Floability**.

Use the prepared tutorial server or your own x86-64 Linux system.

## Tutorial outline

### Part I — TaskVine and Sciunit · 90 minutes

| Time | Topic | Materials |
| ---: | --- | --- |
| 10 min | **Tutorial overview** — tutorial goals, the portability problem, the three-tool ecosystem, and the TaskVine manager-worker model | [Slides](https://docs.google.com/presentation/d/1e2JFOzICOrHIfSSw8wUmjQYOHnHD264haOwoWXQ-Azs/edit?usp=sharing) |
| 15 min | **Access, setup, and TaskVine quickstart** | [Live setup](01-access-and-setup/index.md) · [Hands-on](02-taskvine/quickstart.md) |
| 35 min | **TaskVine application structure and execution** — tasks, files, workers, and result collection | [Slides](https://docs.google.com/presentation/d/1e2JFOzICOrHIfSSw8wUmjQYOHnHD264haOwoWXQ-Azs/edit?usp=sharing) · [Documentation](https://cctools.readthedocs.io/en/stable/taskvine/) · [Matrix Multiplication](02-taskvine/matrix.md) · [MobileNet Batch Inference](02-taskvine/mobilenet.md) |
| 30 min | **Reproducible execution with Sciunit** — capture, inspect, and reproduce an execution | [Slides](https://docs.google.com/presentation/d/1e2JFOzICOrHIfSSw8wUmjQYOHnHD264haOwoWXQ-Azs/edit?usp=sharing) · [Hands-on](03-sciunit/index.md) |

### Break · 15 minutes

### Part II — Floability · 75 minutes

| Time | Topic | Materials |
| ---: | --- | --- |
| 10 min | **Floability overview** — portable workflow deployment and the backpack model | [Slides](https://docs.google.com/presentation/d/1XD6TIsesOlJ6elJ7VN78FTmTiNeLaoi4FTrgc3tBd54/edit?usp=sharing) · [Overview](04-floability/index.md) |
| 10 min | **Run your first backpack** — execute a Python workflow and watch its results in the terminal | [Hands-on](04-floability/first-backpack.md) |
| 15 min | **Run your first interactive backpack** — run the same workload from a notebook through JupyterLab | [Hands-on](04-floability/first-interactive-backpack.md) |
| 10 min | **Structure of a backpack** — compare their workflow, software, data, and compute specifications | [Slides](https://docs.google.com/presentation/d/1XD6TIsesOlJ6elJ7VN78FTmTiNeLaoi4FTrgc3tBd54/edit?usp=sharing) · [Guide](04-floability/backpack-structure.md) |
| 15 min | **Create and run a backpack** — generate and customize a script or notebook template | [Hands-on](04-floability/create-backpack.md) |
| 10 min | **Generate a backpack automatically** — use Audit to produce initial specifications from a working notebook environment | [Hands-on](04-floability/audit.md) |
| 5 min | **Wrap-up and questions** | Key takeaways and next steps |

## What you will learn

- Build and run a distributed workflow with TaskVine.
- Capture and reproduce an application with Sciunit.
- Package and run script or notebook workflows as Floability backpacks.

## Related resources

- [TaskVine documentation](https://cctools.readthedocs.io/en/stable/taskvine/)
- [Sciunit](https://github.com/radiant-systems-lab/sciunit)
- [Floability documentation](https://floability.readthedocs.io/)
- [Floability Hub](https://github.com/floability-hub)

[**Go to Access and Setup →**](01-access-and-setup/index.md)
