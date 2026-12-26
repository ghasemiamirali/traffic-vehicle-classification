# Final Evaluation Report
## Traffic Vehicle Classification

## 1. Overview

This report presents the final evaluation of the Traffic Vehicle Classification project. It summarizes the experiments, compares the developed models, evaluates the selected model on the test dataset, and discusses its performance and limitations.

The main objective was to develop a deep learning model capable of classifying traffic vehicle images into eight categories.

## 2. Dataset Summary

The project uses eight vehicle classes:

- Ambulance
- Autobus
- Kamyun
- Kamyunet
- Minibus
- Savari
- Taxi
- Vanet

The dataset was divided as follows:

| Dataset | Number of Images |
|---|---:|
| Training | 320 |
| Validation | 80 |
| Testing | 400 |
| **Total** | **800** |

The training and validation sets were created from the original 400-image training dataset using a stratified 80/20 split. Each class contains 40 training images and 10 validation images.

The test dataset was kept separate and used only for final evaluation.

### Preprocessing

All images were processed using the following steps:

1. Resizing to 224 × 224 pixels.
2. Converting images to PyTorch tensors.
3. Normalizing using ImageNet mean and standard deviation values.

## 3. Model Development and Comparison

Four model configurations were evaluated during development.

### 3.1 Baseline CNN

A custom Convolutional Neural Network was developed as the initial model.

- Optimizer: Adam
- Learning rate: 0.001
- Loss function: CrossEntropyLoss
- Training epochs: 20
- Trainable parameters: 19,912

**Best results:**

| Metric | Result |
|---|---:|
| Best Validation Loss | 1.7825 |
| Best Validation Accuracy | 38.75% |

The baseline model provided an initial benchmark for evaluating more advanced approaches.

### 3.2 Regularized CNN

A second CNN architecture was developed by introducing Dropout regularization.

**Best results:**

| Metric | Result |
|---|---:|
| Best Validation Loss | 1.8296 |
| Best Validation Accuracy | 40.00% |

Dropout slightly improved validation accuracy compared with the baseline model, but validation loss did not improve. Therefore, regularization did not produce a clear overall performance improvement.

### 3.3 Transfer Learning — Feature Extraction

ResNet18 pretrained on ImageNet was used to explore transfer learning.

All pretrained layers were frozen, and only the final fully connected layer was trained.

| Metric | Result |
|---|---:|
| Best Validation Loss | 0.5510 |
| Best Validation Accuracy | 87.50% |
| Trainable Parameters | 4,104 |
| Total Parameters | 11,180,616 |

Feature extraction significantly improved performance compared with the custom CNN architectures.

### 3.4 Transfer Learning — Fine-Tuning

The ResNet18 model was further improved through fine-tuning.

The final convolutional block (`layer4`) and the fully connected classification layer (`fc`) were unfrozen and trained with separate learning rates.

| Metric | Result |
|---|---:|
| Best Validation Loss | 0.2619 |
| Best Validation Accuracy | 90.00% |
| Trainable Parameters | 8,397,832 |

The lowest validation loss was achieved at epoch 15. The highest validation accuracy of 90% occurred at epochs 3 and 4.

The checkpoint selected using the lowest validation loss had a validation accuracy of 88.75%.

Fine-tuning achieved the strongest overall validation performance and was selected for final evaluation.

## 4. Model Comparison

| Model | Best Validation Loss | Best Validation Accuracy |
|---|---:|---:|
| Baseline CNN | 1.7825 | 38.75% |
| Regularized CNN | 1.8296 | 40.00% |
| ResNet18 Feature Extraction | 0.5510 | 87.50% |
| ResNet18 Fine-Tuning | 0.261

