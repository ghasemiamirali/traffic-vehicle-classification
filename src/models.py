
# Import required libraries

import torch
import torch.nn as nn


# Define the baseline CNN architecture

class BaselineCNN(nn.Module):

    def __init__(self, num_classes):

        super().__init__()

        # Feature extraction layers
        self.features = nn.Sequential(

            # Convolution Block 1
            nn.Conv2d(3, 32, kernel_size=3, padding=1),
            nn.ReLU(),
            nn.MaxPool2d(kernel_size=2),

            # Convolution Block 2
            nn.Conv2d(32, 64, kernel_size=3, padding=1),
            nn.ReLU(),
            nn.MaxPool2d(kernel_size=2)
        )

        # Reduce feature map dimensions
        self.pool = nn.AdaptiveAvgPool2d((1, 1))

        # Classification layer
        self.classifier = nn.Linear(64, num_classes)


    def forward(self, x):

        x = self.features(x)
        x = self.pool(x)
        x = torch.flatten(x, start_dim=1)
        x = self.classifier(x)

        return x




# Define a regularized CNN architecture using Dropout

class RegularizedCNN(nn.Module):

    def __init__(self, num_classes, dropout_rate=0.5):

        super().__init__()

        # Feature extraction layers
        self.features = nn.Sequential(

            # Convolution Block 1
            nn.Conv2d(3, 32, kernel_size=3, padding=1),
            nn.ReLU(),
            nn.MaxPool2d(kernel_size=2),

            # Convolution Block 2
            nn.Conv2d(32, 64, kernel_size=3, padding=1),
            nn.ReLU(),
            nn.MaxPool2d(kernel_size=2)
        )

        # Reduce feature map dimensions
        self.pool = nn.AdaptiveAvgPool2d((1, 1))

        # Classification layers with Dropout
        self.classifier = nn.Sequential(
            nn.Dropout(p=dropout_rate),
            nn.Linear(64, num_classes)
        )


    def forward(self, x):

        x = self.features(x)
        x = self.pool(x)
        x = torch.flatten(x, start_dim=1)
        x = self.classifier(x)

        return x