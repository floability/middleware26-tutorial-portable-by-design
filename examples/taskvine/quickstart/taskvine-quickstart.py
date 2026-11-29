#!/usr/bin/env python3

import ndcctools.taskvine as vine


manager = vine.Manager(port=0)
print(f"Listening on port: {manager.port}")

shared_text = manager.declare_url(
    "https://www.mirrorservice.org/sites/ftp.ibiblio.org/pub/docs/books/gutenberg/2/6/0/2600/2600-0.txt",
    cache="workflow",
)

keywords = ["needle", "house", "water", "war", "peace"]

print("\nSubmitting tasks...")
for keyword in keywords:
    task = vine.Task(f"grep -i {keyword} warandpeace.txt | wc")
    task.add_input(shared_text, "warandpeace.txt")
    task.set_cores(1)
    manager.submit(task)

# Define the local worker that will run the submitted tasks.
factory = vine.Factory("local", manager=manager)
factory.min_workers = 1
factory.max_workers = 1
factory.timeout = 60

print("Starting the local factory...")
succeeded = 0

with factory:
    while not manager.empty():
        completed = manager.wait(5)
        if not completed:
            continue

        if completed.successful():
            succeeded += 1
            print(f"Task {completed.id} succeeded: {completed.output.strip()}")
        else:
            print(f"Task {completed.id} failed: {completed.result}")

print(f"\nQuickstart complete: {succeeded} of {len(keywords)} tasks succeeded.")

if succeeded != len(keywords):
    raise SystemExit(1)
