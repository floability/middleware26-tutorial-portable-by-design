# Sciunit Quickstart

## Before you begin

Complete [Access and Setup](../01-access-and-setup/index.md) before starting.

<span class="tutorial-route-label tutorial-route--live">Live tutorial</span>

Activate the shared tutorial environment:

``` { .bash .copy }
source /opt/tutorial/activate.sh
```

<span class="tutorial-route-label tutorial-route--self-managed">Self-managed</span>

Activate the environment you created during setup:

``` { .bash .copy }
conda activate tutorial-env
```

**Continue with either setup**

## Creating your Sciunit Project
Move into home folder and create your first Sciunit project. This will help to keep all related executions in one place:
``` { .bash .copy }
cd
sciunit create project-quickstart
```
This will show an output similar to this:
```
Opened empty sciunit at /home/user02/sciunit/project-quickstart
```

## Auditing Basic Linux Commands with Sciunit

### pwd

Run the Linux command `pwd`:
``` { .bash .copy }
sciunit exec pwd
```
This will display the contents of your current directory show you an output similar to this:
```
/home/user02
[project-quickstart e1] pwd
 Date: Fri, 11 Sep 2026 17:07:13 +0000
```

### date

Run the Linux command `date`:
``` { .bash .copy }
sciunit exec date
```
This will show an output similar to this:
```
Fri Sep 11 17:09:31 UTC 2026

[project-quickstart e2] date
 Date: Fri, 11 Sep 2026 17:09:31 +0000
```

You can view the list of containerized executions through:
``` { .bash .copy }
sciunit list
```
This will show the list of containers similar to this:
```
   e1 Sep 11 17:07 pwd
   e2 Sep 11 17:09 date
```
You can see more details for each container as well:
``` { .bash .copy }
sciunit show e1
```
This will show details of `e1` similar to this:
```
     id: e1
sciunit: project-quickstart
command: pwd
   size: 178.01 MB
started: 2026-09-11 17:07
```

### Hello World Script
Now, you can execute and audit a simple bash script. Create a new file named `hello.sh` as follows:
``` { .bash .copy }
cat > hello.sh <<'EOF'
#!/bin/sh
echo 'hello, world'
EOF
```
Update file permissions to execute it:
``` { .bash .copy }
chmod u+x hello.sh
```
You can run this program to get its output:
``` { .bash .copy }
./hello.sh
```
This will show the following output:
```
hello, world
```
Now, you can capture its execution with Sciunit:
``` { .bash .copy }
sciunit exec ./hello.sh
```
This will show you the following output:
```
hello, world

[project-quickstart e3] ./hello.sh
 Date: Fri, 11 Sep 2026 17:17:05 +0000
```
You can see that there are three containerized executions in this project now:
``` { .bash .copy }
sciunit list
```
This will show you an output similar to this:
```
   e1 Sep 11 17:07 pwd
   e2 Sep 11 17:09 date
   e3 Sep 11 17:17 ./hello.sh
```

## Repeat Containerized Executions with Sciunit
You can pick and repeat any of the stored executions from this list. For example, repeat the last execution to get the same output:
``` { .bash .copy }
sciunit repeat e3
```
This will show the following output:
```
hello, world
```
Repeat the first execution:
``` { .bash .copy }
sciunit repeat e1
```
This will show an output similar to this:
```
/home/user02
```

[**Next: Run a multi-step workflow with Sciunit →**](rag-lite.md)
