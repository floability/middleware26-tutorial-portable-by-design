#!/usr/bin/env python3
"""Multiply two pairs of CSV matrices, then multiply their results."""

from pathlib import Path

import ndcctools.taskvine as vine


EXAMPLE_DIR = Path(__file__).resolve().parent
DATA_DIR = EXAMPLE_DIR / "data"
OUTPUT_DIR = EXAMPLE_DIR / "outputs"


def multiply_matrix_files(input_a, input_b, output):
    """Read two CSV matrices, multiply them, and write the result as CSV.

    This function is self-contained because PythonTask executes it on a worker.
    """
    import numpy as np

    matrix_a = np.loadtxt(input_a, delimiter=",")
    matrix_b = np.loadtxt(input_b, delimiter=",")
    result = np.matmul(matrix_a, matrix_b)
    np.savetxt(output, result, delimiter=",", fmt="%g")
    return result.tolist()


def main():
    manager = vine.Manager(port=0, shortname="matrix-files")
    print(f"TaskVine manager {manager.name} listening on port {manager.port}")

    OUTPUT_DIR.mkdir(exist_ok=True)

    # Declare the input matrices, two temporary files, and the final output.
    matrix_a = manager.declare_file(str(DATA_DIR / "matrix-a.csv"))
    matrix_b = manager.declare_file(str(DATA_DIR / "matrix-b.csv"))
    matrix_c = manager.declare_file(str(DATA_DIR / "matrix-c.csv"))
    matrix_d = manager.declare_file(str(DATA_DIR / "matrix-d.csv"))
    result_ab = manager.declare_temp()
    result_cd = manager.declare_temp()
    result_abcd = manager.declare_file(str(OUTPUT_DIR / "result-abcd.csv"))

    # Define the local workers.
    factory = vine.Factory(manager=manager, batch_type="local", min_workers=1, max_workers=2, timeout=60)

    with factory:
        print("Submitting three file-based PythonTasks...")
        # The first PythonTask reads A and B from its private worker sandbox.
        task_ab = vine.PythonTask(
            multiply_matrix_files,
            "matrix-a.csv",
            "matrix-b.csv",
            "result.csv",
        )
        task_ab.add_input(matrix_a, "matrix-a.csv")
        task_ab.add_input(matrix_b, "matrix-b.csv")
        task_ab.add_output(result_ab, "result.csv")
        task_ab.set_tag("A x B")
        task_ab.set_cores(1)
        manager.submit(task_ab)

        # The second PythonTask repeats the same operation for C and D.
        task_cd = vine.PythonTask(
            multiply_matrix_files,
            "matrix-c.csv",
            "matrix-d.csv",
            "result.csv",
        )
        task_cd.add_input(matrix_c, "matrix-c.csv")
        task_cd.add_input(matrix_d, "matrix-d.csv")
        task_cd.add_output(result_cd, "result.csv")
        task_cd.set_tag("C x D")
        task_cd.set_cores(1)
        manager.submit(task_cd)

        # The final task depends on the output files of the first two tasks.
        task_abcd = vine.PythonTask(
            multiply_matrix_files,
            "result-ab.csv",
            "result-cd.csv",
            "result.csv",
        )
        task_abcd.add_input(result_ab, "result-ab.csv")
        task_abcd.add_input(result_cd, "result-cd.csv")
        task_abcd.add_output(result_abcd, "result.csv")
        task_abcd.set_tag("(A x B) x (C x D)")
        task_abcd.set_cores(1)
        manager.submit(task_abcd)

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

    print("\nFile-based PythonTask matrix multiplication complete.")
    print("Output: outputs/result-abcd.csv")


if __name__ == "__main__":
    main()
