# Day 10 – Transfer Learning

## Cats vs Dogs Image Classification Using MobileNetV2

### What is Transfer Learning?

Transfer Learning is a technique in which a pre-trained model is used to solve a new problem. It saves training time, reduces computational cost, and helps achieve high accuracy without training a model from scratch.

### Why MobileNetV2?

I chose MobileNetV2 because it is lightweight, fast, and computationally efficient. It uses pre-trained ImageNet weights to extract useful image features.

### Model Configuration and Observations

- Dataset: Cats vs Dogs (TFDS)
- Training and validation split: 80:20
- Image size: 160 × 160 pixels
- Pre-trained model: MobileNetV2
- Base model layers: Frozen
- Batch size: 32
- Epochs: 10
- Learning rate: 0.001
- Dropout: 0.3
- Optimizer: Adam
- Loss function: Binary Cross-Entropy

The initial training achieved excellent validation accuracy. Therefore, additional fine-tuning, data augmentation, and hyperparameter experiments were not required.

### Final Validation Accuracy

| Metric | Accuracy |
|---|---:|
| Minimum Target | 90% |
| Desired Target | 93% |
| Final Validation Accuracy | 98.34% |

**Status: Desired target successfully achieved.**

### Training and Validation Accuracy

![Training Accuracy](training_accuracy.png)

### Training and Validation Loss

![Training Loss](training_loss.png)

### Sample Predictions

![Sample Predictions](sample_predictions.png)

Green labels represent correct predictions, while red labels represent incorrect predictions.

### Key Challenges

- Resolving missing package errors.
- Loading and preprocessing the dataset.
- Managing dataset variables in Google Colab.
- Saving graphs and prediction images.

### Lessons Learned

- Understanding Transfer Learning.
- Using pre-trained CNN models.
- Freezing base model layers.
- Adding custom classification layers.
- Training and evaluating an image classification model.
- Visualizing model performance and predictions.

### Conclusion

The Cats vs Dogs classifier successfully achieved a validation accuracy of 98.34% using MobileNetV2 and Transfer Learning, exceeding the desired target of 93%.
