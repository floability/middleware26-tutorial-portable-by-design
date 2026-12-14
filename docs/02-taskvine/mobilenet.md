# MobileNet Batch Inference

Classify four images with MobileNetV2. Each TaskVine task processes a batch of
two images.

## 1. Enter the example directory

Activate `tutorial-env` using [Access and Setup](../01-access-and-setup/index.md).
Then enter the directory containing the two scripts and the input images.

``` { .bash .copy }
cd ~/tutorial/examples/taskvine/mobilenet-batch-inference
```

## 2. Run the PythonTask version

``` { .bash .copy }
python mobilenet-python-task.py
```

Allow time on the first run to download the model and labels. A successful run
ends with these lines.

```text
MobileNet PythonTask batch inference complete.
Classified 4 images in 2 batches using 2 independent model loads.
```

## How the PythonTask version works

### Define the Python function

`classify_image_batch` loads the MobileNet model into an ONNX Runtime session
and returns the top predictions for each image in its batch.

```python
def classify_image_batch(model_path, labels_path, image_paths, top_k):
    ...
    session = ort.InferenceSession(
        model_path,
        sess_options=session_options,
        providers=["CPUExecutionProvider"],
    )
    # Run session.run(...) for each image and collect the top-k predictions.
    ...
    return {"predictions": predictions}  # Run metadata omitted.
```

### Start the manager

```python
manager = vine.Manager(port=0, shortname="mobilenet-python-task")
```

The manager chooses an available port and tracks the declared model, label,
and image files.

### Submit one PythonTask per batch

The program reads the image files in `images/`, groups them into batches, and
submits one PythonTask for each batch.

```python
task = vine.PythonTask(
    classify_image_batch,
    "model.onnx",
    "labels.txt",
    sandbox_image_paths,
    TOP_K,
)
task.add_input(model_file, "model.onnx")
task.add_input(labels_file, "labels.txt")
# Attach the images for this batch.
...
task_id = manager.submit(task)
```

TaskVine stages the declared files under the names the function uses inside
its worker sandbox.

### Wrap submission and collection in the inline factory

```python
factory = vine.Factory(manager=manager, batch_type="local", workers=1, cores=1, timeout=60)

with factory:
    # Submit all batches.
    for batch_number, image_batch in enumerate(image_batches, start=1):
        ...
    for completed in manager.as_completed(pbar=True):
        ...
```

The factory manages one local worker with one core. The manager reads the
predictions from `completed.output` as each batch finishes.

## Reuse the model with a Function Library

Each PythonTask creates its own ONNX session, so two batches load the model
twice. The serverless version loads the model and labels once when a
persistent Function Library starts.

### Initialize the shared session and labels

The initializer returns a dictionary with the keys that each call reads from
the library.

```python
def initialize_mobilenet_library(model_path, labels_path):
    import onnxruntime as ort

    session = ort.InferenceSession(model_path, providers=["CPUExecutionProvider"])
    labels = ...  # Read the ImageNet labels from labels_path.
    return {"inference_session": session, "imagenet_labels": labels}
```

### Attach the model and labels to the library

```python
library = manager.create_library_from_functions(
    "mobilenet-inference",
    classify_image_batch,
    add_env=False,
    exec_mode="direct",
    library_context_info=[
        initialize_mobilenet_library,
        ["model.onnx", "labels.txt"],
        {},
    ],
)
library.add_input(model_file, "model.onnx")
library.add_input(labels_file, "labels.txt")
...
manager.install_library(library)
```

### Call the function for each image batch

The function takes the image paths and `top_k` and reads the shared session
and labels from the library.

```python
def classify_image_batch(image_paths, top_k):
    ...
    session = load_variable_from_library("inference_session")
    labels = load_variable_from_library("imagenet_labels")
    # Run inference with the shared session and collect the top-k predictions.
    ...
    return {"predictions": predictions}  # Run metadata omitted.
```

The manager submits one `FunctionCall` per batch. Each call attaches its own
image files.

```python
call = vine.FunctionCall(
    "mobilenet-inference",
    "classify_image_batch",
    sandbox_image_paths,
    TOP_K,
)
...
task_id = manager.submit(call)
```

## 3. Run the serverless version

From the same directory, run the serverless script.

``` { .bash .copy }
python mobilenet-serverless.py
```

Both batches should print the same model-load ID. A successful run ends with
these lines.

```text
MobileNet serverless batch inference complete.
Classified 4 images in 2 batches using 1 shared model load.
```

[**Next: Sciunit overview →**](../03-sciunit/index.md)
