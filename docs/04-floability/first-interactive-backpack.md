# Run Your First Interactive Backpack

**Session time:** 15 minutes

You just used `floability execute` to run a Python script entirely in the
terminal. In this exercise, you will deploy the notebook-based
**matrix-multiplication** backpack with `floability run`, open JupyterLab, and
observe the same TaskVine workload interactively.

```text
Script backpack       floability execute    terminal output
Notebook backpack     floability run        JupyterLab
```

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

## 1. Start the backpack from Floability Hub

You ran the first backpack from a directory. Here, `hub:NAME` runs an example
from [Floability Hub](https://github.com/floability-hub). For another public
GitHub repository, pass its full repository URL as
`--backpack https://github.com/OWNER/REPO`.

``` { .bash .copy }
floability run --backpack hub:matrix-multiplication
```

!!! note "Backpack directory"

    By default, Floability clones the backpack to
    `~/floability-base-dir/backpacks/floability-hub/matrix-multiplication`.
    To choose another directory, add `--clone-to /path/to/matrix-multiplication`.

Do not add `--batch-type` for this exercise. Floability will launch local
TaskVine workers on the tutorial machine. You do not need to start
`vine_factory` or `vine_worker` in another terminal; Floability manages the
workers for this backpack.

The first run may take a few minutes. Leave this terminal open.

## 2. Open JupyterLab

<span class="tutorial-route-label tutorial-route--live">Live tutorial</span>

Once Floability stages the data, prepares the Conda environment, and starts
JupyterLab, it prints instructions like these, with your username, server,
port, and token filled in.

```text
1. Open a terminal and run the following command:
   ssh -L localhost:8888:localhost:8888 <USERNAME>@<SERVER>

2. Open a web browser and enter the following URL:
   http://localhost:8888/lab/?token=<TOKEN>
```

1. Open a **new terminal window on your own computer** at your **local shell
   prompt**. Keep the existing SSH session open for Floability.
2. Copy the complete SSH command from **instruction 1 in your Floability
   terminal output**. Paste it into the new local terminal, sign in with your
   tutorial password, and leave the window open.
3. Once the tunnel connects, copy the complete URL from **instruction 2 in
   your Floability terminal output** and open it in your browser.

<span class="tutorial-route-label tutorial-route--self-managed">Self-managed</span>

If Floability runs on the same computer as your browser, open the `local:`
URL printed in the terminal. For a remote run, follow the tunnel steps above.

**Continue with either setup**

## 3. Run the workflow

JupyterLab opens in the backpack’s `workflow` directory. Open
`matrix-multiplication.ipynb` in the file browser and run the cells in order.
The notebook discovers ten staged matrix files and submits one multiplication
for every unique pair.

```text
10 × 9 / 2 = 45 tasks
```

A successful run completes all 45 TaskVine tasks and reports the five matrix
pairs with the largest Frobenius norms. Task completion order and worker
addresses may differ between runs.

## 4. Save and stop the run

1. Save the notebook in JupyterLab.
2. In the terminal running Floability, press `Ctrl+C` to stop JupyterLab and
   the workers. Floability syncs the saved notebook back to the backpack.
3. If you opened an SSH tunnel, type `exit` in the tunnel terminal to close
   that connection.

For each new run, copy the newly printed SSH command and URL. JupyterLab may
choose a different port.

## What Floability handled

During this one command, Floability:

1. validated the backpack;
2. created an isolated run instance;
3. downloaded and cached the matrix inputs;
4. created and packed the declared software environment;
5. launched local TaskVine workers;
6. started JupyterLab inside the prepared environment; and
7. cleaned up the processes when you stopped the run.

[**Next: Structure of a backpack →**](backpack-structure.md)
