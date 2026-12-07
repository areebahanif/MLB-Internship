# Day 9 – CNN and Fashion MNIST Image Classification

## Overview
The objective of this task was to build, train, and evaluate
a CNN using TensorFlow/Keras and the Fashion MNIST dataset.

## Why CNNs are Better than ANNs for Images
CNNs automatically extract image features such as edges,
shapes, and patterns while preserving spatial information.
This makes them more effective for image classification.

## Purpose of Convolution and Pooling Layers
- Convolution Layer: Extracts important features from images.
- Max Pooling Layer: Reduces image dimensions while retaining
  important features.

## Model Architecture
- Input Layer (28 × 28 × 1)
- Convolution Layer (32 filters, ReLU)
- Max Pooling Layer (2 × 2)
- Convolution Layer (64 filters, ReLU)
- Max Pooling Layer (2 × 2)
- Flatten Layer
- Dense Layer (128 neurons, ReLU)
- Output Layer (10 neurons, Softmax)

## Training Configuration
- Optimizer: Adam
- Loss Function: Sparse Categorical Crossentropy
- Epochs: 10
- Batch Size: 32
- Validation Split: 20%

## Final Model Performance

| Metric | Result |
|--------|--------|
| Training Accuracy | 95.85% |
| Testing Accuracy | 91.33% |
| Testing Loss | 0.2844 |

## Training and Validation Accuracy

![Accuracy Graph](./training_accuracy.png)

## Training and Validation Loss

![Loss Graph](./training_loss.png)

## Confusion Matrix

![Confusion Matrix](./confusion_matrix.png)

## Sample Predictions

![Sample Predictions](./sample_predictions.png)

## Correctly Classified Images

![Correct Predictions](./correct_predictions.png)

## Incorrectly Classified Images

## Incorrectly Classified Images

![Incorrect Predictions](./incorrect_predictions.png)

## Challenges Faced and Solutions
- Image shape mismatch: Resolved by reshaping images
  according to CNN input requirements.
- Dataset preprocessing: Normalized pixel values between
  0 and 1 for efficient training.
- Incorrect predictions: Analyzed using a confusion matrix
  and sample prediction images.

## Conclusion
This task helped me understand CNN architecture, image
classification, model training, and performance evaluation.
The model achieved a testing accuracy of 91.33%.
