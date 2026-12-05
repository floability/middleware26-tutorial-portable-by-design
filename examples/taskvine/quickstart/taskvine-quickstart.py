#!/usr/bin/env python3

import ndcctools.taskvine as vine


manager = vine.Manager(port=0)
print(f"Listening on port: {manager.port}")

shared_text = manager.declare_url(
    "https://www.mirrorservice.org/sites/ftp.ibiblio.org/pub/docs/books/gutenberg/2/6/0/2600/2600-0.txt",
    cache="workflow",
)

keywords = ["needle", "house", "water", "war", "peace"]

# Define the local worker.
factory = vine.Factory(manager=manager, batch_type="local", workers=1, timeout=60)

print("Starting the local factory...")
succeeded = 0

with factory:
    print(f"Submitting {len(keywords)} tasks...")
    for keyword in keywords:
        task = vine.Task(f"grep -i {keyword} warandpeace.txt | wc")
        task.add_input(shared_text, "warandpeace.txt")
        task.set_cores(1)
        manager.submit(task)

    print("Running tasks...")
    for completed in manager.as_completed(pbar=True):
        output = (completed.output or "").strip()
        if completed.successful():
            succeeded += 1
            print(f"Task {completed.id} succeeded: {output}")
        elif completed.completed():
            print(f"Task {completed.id} failed with exit code {completed.exit_code}: {output}")
        else:
            print(f"Task {completed.id} incomplete: {completed.result}")

print(f"\nQuickstart complete: {succeeded} of {len(keywords)} tasks succeeded.")

if succeeded != len(keywords):
    raise SystemExit(1)
