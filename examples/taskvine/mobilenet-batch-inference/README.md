# MobileNet Batch Inference

This example classifies four images with MobileNetV2 in two TaskVine
microbatches. It provides two versions of the same application:

| Program | TaskVine interface | Model loading |
| --- | --- | --- |
| `mobilenet-python-task.py` | Ordinary `PythonTask` | Each task loads its own ONNX session. |
| `mobilenet-serverless.py` | Function Library and `FunctionCall` | One persistent library process loads and reuses the ONNX session. |

Both versions use the same four images, batches, model, labels, manager pattern,
file declarations, and result format. This makes the execution mechanism the
important difference.

## Activate the tutorial environment

The tutorial's `tutorial-env` already contains all dependencies declared in `environment.yml`. Activate it using the command for your setup, then enter the example directory:

```bash
cd ~/tutorial/examples/taskvine/mobilenet-batch-inference
```

See the complete [MobileNet participant instructions](../../../docs/02-taskvine/mobilenet.md) for the live and self-managed activation commands.

## Run the PythonTask version

```bash
python mobilenet-python-task.py
```

The program starts its own local factory. A successful run ends with:

```text
MobileNet PythonTask batch inference complete.
Classified 4 images in 2 batches using 2 independent model loads.
```

## Run the serverless version

Run this command in the same terminal after the PythonTask version finishes.

```bash
python mobilenet-serverless.py
```

A successful run ends with:

```text
MobileNet serverless batch inference complete.
Classified 4 images in 2 batches using 1 shared model load.
```

The repeated model-load identifier shows that both Function Calls executed in
the same persistent library process. Both programs start and stop their own
factory. Each factory provides one worker with one core, so the serverless
run can keep one Function Library instance available for both calls.

On the first run, allow additional time for TaskVine to retrieve the pinned
13.3 MiB MobileNetV2 model and ImageNet labels.

## What to compare

The applications deliberately follow the same progression:

1. Define the worker-side inference operation.
2. Discover and batch four images.
3. Create the manager.
4. Declare the model, labels, and images.
5. Define the local worker.
6. Start the factory and submit two microbatches.
7. Collect and validate the predictions with a progress bar.

The PythonTask program sends the model and labels to each ordinary task and
initializes a new ONNX session inside that task. The serverless program attaches
the model and labels to a Function Library, initializes its ONNX session once,
and sends only image microbatches in later Function Calls.

## Data and model

The repository contains four resized Wikimedia Commons images for a quick smoke
test. The images are examples, not an accuracy benchmark.

| Local file | Creator | License | Source |
| --- | --- | --- | --- |
| `golden-retriever.jpg` | Janneke Vreugdenhil; derivative by Anka Friedrich | Public domain | [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Golden_Retriever_Dukedestiny01_drvd.jpg) |
| `school-bus.jpg` | Atomic Taco | CC BY-SA 2.0 | [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:IC_CE_school_bus_(shortened_chassis).jpg) |
| `strawberry.jpg` | Ivar Leidus | CC BY-SA 4.0 | [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Garden_strawberry_(Fragaria_%C3%97_ananassa)_single2.jpg) |
| `tabby-cat.jpg` | Alvesgaspar | CC BY-SA 3.0 | [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Cat_November_2010-1a.jpg) |

Model provenance:

- [ONNX Model Zoo MobileNetV2](https://huggingface.co/onnxmodelzoo/mobilenetv2-10), Apache-2.0
- Pinned model revision: `02be6d5da12f60afa5b76260fc44f9f715b4cf75`
- Pinned labels revision: `4f43949841cb55a0b98dc8fcd045431ccafd9f96`
