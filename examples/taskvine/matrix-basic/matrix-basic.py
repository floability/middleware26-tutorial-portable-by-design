#!/usr/bin/env python3
"""Multiply two hardcoded matrix pairs with TaskVine PythonTask."""

import ndcctools.taskvine as vine


def multiply_matrix(matrix_a, matrix_b):
    """Return the matrix product of matrix_a and matrix_b."""
    import numpy as np

    return np.matmul(matrix_a, matrix_b).tolist()


def main():
    manager = vine.Manager(port=0, shortname="matrix-basic")
    print(f"TaskVine manager {manager.name} listening on port {manager.port}")

    # Four hardcoded matrices make two independent multiplication tasks.
    matrix_a = [[1, 2], [3, 4]]
    matrix_b = [[5, 6], [7, 8]]
    matrix_c = [[2, 0], [0, 2]]
    matrix_d = [[3, 1], [4, 2]]

    # Define the local workers.
    factory = vine.Factory(manager=manager, batch_type="local", min_workers=1, max_workers=2, timeout=60)

    with factory:
        print("Submitting two PythonTasks...")
        # A PythonTask runs a Python function with Python arguments on a worker.
        task_ab = vine.PythonTask(multiply_matrix, matrix_a, matrix_b)
        task_ab.set_tag("A x B")
        task_ab.set_cores(1)
        manager.submit(task_ab)

        task_cd = vine.PythonTask(multiply_matrix, matrix_c, matrix_d)
        task_cd.set_tag("C x D")
        task_cd.set_cores(1)
        manager.submit(task_cd)

        print("Running tasks...")
        for completed in manager.as_completed(pbar=True):
            if not completed.successful():
                raise RuntimeError(
                    f"Task {completed.tag} failed with TaskVine result "
                    f"{completed.result}"
                )
            if isinstance(completed.output, Exception):
                raise RuntimeError(
                    f"Task {completed.tag} raised {completed.output!r}"
                )

            print(
                f"Completed {completed.tag} on {completed.addrport}: "
                f"{completed.output}"
            )

    print("\nBasic PythonTask matrix multiplication complete.")


if __name__ == "__main__":
    main()
