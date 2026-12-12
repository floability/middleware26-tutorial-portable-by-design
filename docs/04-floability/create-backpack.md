# Create and Run Your Own Backpack

**Session time:** 15 minutes

Complete [the setup below](#before-you-begin), then choose **one** path.
Both create a backpack at `~/tutorial/created-backpacks/my-taskvine-backpack`.

- [Notebook with managed data](#notebook-with-managed-data) is the recommended path for the live tutorial. Run it in JupyterLab.
- [Python script](#python-script) runs a simpler workflow in your terminal.

For other creation options, see the
[Create Your First Backpack guide](https://floability.readthedocs.io/en/stable/getting-started/create-first-backpack/).

## Before you begin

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

Create a location for the backpack:

``` { .bash .copy }
mkdir -p ~/tutorial/created-backpacks
```

## Notebook with managed data

### 1. Create and inspect the notebook backpack

``` { .bash .copy }
floability backpack init \
  --name ~/tutorial/created-backpacks/my-taskvine-backpack \
  --from-template taskvine-data
find ~/tutorial/created-backpacks/my-taskvine-backpack -maxdepth 3 -type f | sort
```

The template creates `workflow/my-taskvine-backpack.ipynb`, software and
compute specifications, and `data/data.yml` for one local and one remote
text input.

### 2. Configure the notebook backpack

If you have the matrix backpack from [Run Your First Backpack](first-backpack.md),
copy its software specification to reuse the Conda environment.

``` { .bash .copy }
cp ~/tutorial/examples/backpacks/matrix-multiplication-script/software/environment.yml \
  ~/tutorial/created-backpacks/my-taskvine-backpack/software/environment.yml
```

Open the compute specification to configure one local worker.

``` { .bash .copy }
nano ~/tutorial/created-backpacks/my-taskvine-backpack/compute/compute.yml
```

Replace the file contents with this YAML.

``` { .yaml .copy }
vine_factory_config:
  min-workers: 1
  max-workers: 1
  cores: 1
  memory: 2048
  disk: 4096
```

Save with `Ctrl-O`, press `Enter`, and exit with `Ctrl-X`. Floability will use
this file to start one local worker.

### 3. Run the notebook

``` { .bash .copy }
floability run \
  --backpack ~/tutorial/created-backpacks/my-taskvine-backpack
```

[Open JupyterLab](first-interactive-backpack.md#2-open-jupyterlab) using the
connection instructions Floability prints for this run. Open
`my-taskvine-backpack.ipynb` in the file browser and run all cells. The
workflow processes two staged text files.

### 4. Edit and rerun the notebook

Find the cell defining `worker_function`. Add `"love"` to its keyword tuple.

``` { .python .copy }
def worker_function(file_path, keywords=("war", "peace", "love")):
```

Use **Kernel → Restart Kernel and Run All Cells** to create a fresh TaskVine
manager and rerun the workflow. The results should include a count for
`love`.

Save the notebook. Press `Ctrl+C` in the Floability terminal to stop the run.
If you opened an SSH tunnel, type `exit` in the tunnel terminal to close it.

[**Next → Generate a backpack automatically**](audit.md)

## Python script

### 1. Create and inspect the script backpack

``` { .bash .copy }
floability backpack init \
  --name ~/tutorial/created-backpacks/my-taskvine-backpack \
  --from-template taskvine \
  --script
find ~/tutorial/created-backpacks/my-taskvine-backpack -maxdepth 3 -type f | sort
```

The template creates `workflow/my-taskvine-backpack.py` and its software and
compute specifications. The script supplies its own inputs.

### 2. Configure the script backpack

If you have the matrix backpack from [Run Your First Backpack](first-backpack.md),
copy its software specification to reuse the Conda environment.

``` { .bash .copy }
cp ~/tutorial/examples/backpacks/matrix-multiplication-script/software/environment.yml \
  ~/tutorial/created-backpacks/my-taskvine-backpack/software/environment.yml
```

Open the compute specification to configure one local worker.

``` { .bash .copy }
nano ~/tutorial/created-backpacks/my-taskvine-backpack/compute/compute.yml
```

Replace the file contents with this YAML.

``` { .yaml .copy }
vine_factory_config:
  min-workers: 1
  max-workers: 1
  cores: 1
  memory: 2048
  disk: 4096
```

Save with `Ctrl-O`, press `Enter`, and exit with `Ctrl-X`. Floability will use
this file to start one local worker.

### 3. Run the script

``` { .bash .copy }
floability execute \
  --backpack ~/tutorial/created-backpacks/my-taskvine-backpack
```

Look for `[manager] All 20 tasks complete.` and results that are multiples
of two.

### 4. Edit and rerun the script

Open the generated Python file.

``` { .bash .copy }
nano ~/tutorial/created-backpacks/my-taskvine-backpack/workflow/my-taskvine-backpack.py
```

In `worker_function`, change the multiplier from `2` to `3` and save the file.

```python
return {"input": value, "output": value * 3}
```

Run the backpack again.

``` { .bash .copy }
floability execute \
  --backpack ~/tutorial/created-backpacks/my-taskvine-backpack
```

The second run completes 20 tasks and returns multiples of three.

[**Next → Generate a backpack automatically**](audit.md)

## Optional reference

### Reset your generated backpack

To restart your chosen path from a fresh template, remove the backpack and
return to that path's first step.

``` { .bash .copy }
test -d "$HOME/tutorial/created-backpacks/my-taskvine-backpack" &&
  rm -rf -- "$HOME/tutorial/created-backpacks/my-taskvine-backpack"
```

### Start from an existing workflow

Use `--from-workflow` when you already have working code:

```bash
floability backpack init \
  --name ~/tutorial/created-backpacks/my-existing-workflow \
  --from-workflow /path/to/my-workflow.ipynb
```

Floability copies the entrypoint and creates the surrounding scaffold:

```text
my-existing-workflow/
├── compute/
│   └── compute.yml
├── data/
│   └── data.yml             optional
├── software/
│   └── environment.yml
└── workflow/
    └── my-workflow.ipynb    or a Python or shell script
```

Review every generated specification. The software file must contain the
workflow's direct dependencies, the compute file must describe suitable
workers, and `data.yml` must identify any inputs Floability should stage.

#### Connect an existing TaskVine workflow

A standalone TaskVine application may create an arbitrary manager name and
port, then ask you to start a worker or factory manually. Inside a backpack,
Floability chooses the manager name and allowed port range so that the workers
it launches can find the workflow.

Read those values from the environment when creating the manager:

```python
import os
import ndcctools.taskvine as vine

manager_name = os.environ["VINE_MANAGER_NAME"]
ports_text = os.environ.get("VINE_MANAGER_PORTS", "9123,9150")
manager_ports = [
    int(value.strip())
    for value in ports_text.replace(":", ",").split(",")
    if value.strip()
]

manager = vine.Manager(manager_ports, name=manager_name)
```

Remove instructions that launch `vine_worker` or `vine_factory` manually.
Floability starts the workers from `compute/compute.yml`.

[**Next: Generate a backpack automatically →**](audit.md)
