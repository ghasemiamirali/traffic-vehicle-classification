# Traffic Vehicle Classification

A Deep Learning project for classifying traffic vehicle images into 8 categories using Convolutional Neural Networks and Transfer Learning.

## 1. Project Overview

The goal of this project is to develop an image classification model capable of recognizing different types of vehicles from traffic images.

The project explores:
- Data inspection and preparation
- CNN model development
- Regularization techniques
- Transfer learning with ResNet18
- Model evaluation and image prediction

## 2. Dataset

The dataset contains 8 vehicle classes:

- Ambulance
- Autobus
- Kamyun
- Kamyunet
- Minibus
- Savari
- Taxi
- Vanet

| Dataset | Images |
|---|---:|
| Training data | 400 |
| Validation data | 80 |
| Test data | 400 |

The validation set was created from the original training data using a stratified 80/20 split.

All images were resized to 224 × 224 pixels and normalized using ImageNet statistics.

## 3. Models

Three approaches were developed and compared:

1. **Baseline CNN** — A custom convolutional neural network.
2. **Regularized CNN** — A CNN with dropout regularization.
3. **Transfer Learning** — A pretrained ResNet18 model, followed by feature extraction and fine-tuning.

ResNet18 fine-tuning achieved the best validation performance.

## 4. Final Results

The fine-tuned ResNet18 model was selected for final evaluation.

| Metric | Result |
|---|---:|
| Test Loss | 0.3967 |
| Test Accuracy | 88.50% |
| Correct Predictions | 354 / 400 |
| Incorrect Predictions | 46 / 400 |

### Class-wise Performance

| Class | F1-score |
|---|---:|
| Ambulance | 92.16% |
| Autobus | 86.32% |
| Kamyun | 73.68% |
| Kamyunet | 84.00% |
| Minibus | 89.52% |
| Savari | 93.07% |
| Taxi | 95.15% |
| Vanet | 92.93% |

## 5. Project Structure

```text
traffic_vehicle_classification/
│
├── dataset/
│   ├── train/
│   ├── test/
│   └── unclean/
│
├── models/
│   ├── baseline_cnn_best.pth
│   ├── regularized_cnn_best.pth
│   ├── resnet18_feature_extraction.pth
│   └── resnet18_finetuned_best.pth
│
├── notebooks/
│   ├── 01_data_inspection.ipynb
│   ├── 02_data_preparation.ipynb
│   ├── 03_cnn_baseline.ipynb
│   ├── 04_regularization.ipynb
│   ├── 05_transfer_learning.ipynb
│   ├── 06_final_evaluation.ipynb
│   └── 07_prediction_test.ipynb
│
├── reports/
│   └── data_inspection_report.md
│
└── src/
    ├── __init__.py
    ├── data.py
    ├── models.py
    └── predict.py
```

## 6. Making Predictions

The trained model can classify individual images without retraining.

Example:

```python
from src.predict import predict_image

image_path = "path/to/your/image.jpg"

predicted_class, confidence = predict_image(image_path)

print(f"Predicted class: {predicted_class}")
print(f"Confidence: {confidence:.2%}")
```

The prediction function returns the predicted vehicle class and its confidence score.

## 7. Limitations

- The model recognizes only the 8 classes used during training.
- It does not currently have an unknown-class detection mechanism.
- Confidence scores should not be interpreted as guaranteed probabilities of correctness.
- Some visually similar vehicle categories remain challenging to distinguish.

## 8. Conclusion

This project demonstrates an end-to-end vehicle image classification workflow, from dataset inspection and model development to final evaluation and independent image prediction.

The fine-tuned ResNet18 model achieved **88.50% test accuracy** across the 8 vehicle categories.