
# Import required libraries

from pathlib import Path

from torch.utils.data import DataLoader, Subset
from torchvision import datasets, transforms
from sklearn.model_selection import train_test_split


# Define project and dataset paths

PROJECT_PATH = Path(__file__).resolve().parent.parent
DATASET_PATH = PROJECT_PATH / "dataset"

TRAIN_PATH = DATASET_PATH / "train"
TEST_PATH = DATASET_PATH / "test"
UNCLEAN_PATH = DATASET_PATH / "unclean"


# Define preprocessing settings

IMAGE_SIZE = (224, 224)
BATCH_SIZE = 32
RANDOM_STATE = 42


# Create data loaders

def create_data_loaders(batch_size=BATCH_SIZE, random_state=RANDOM_STATE):

    # Define the image transformation pipeline

    transform = transforms.Compose([
        transforms.Resize(IMAGE_SIZE),
        transforms.ToTensor(),
        transforms.Normalize(
            mean=[0.485, 0.456, 0.406],
            std=[0.229, 0.224, 0.225]
        )
    ])

    # Load training and test datasets

    train_dataset = datasets.ImageFolder(
        root=TRAIN_PATH,
        transform=transform
    )

    test_dataset = datasets.ImageFolder(
        root=TEST_PATH,
        transform=transform
    )

    # Verify that training and test classes match

    if train_dataset.class_to_idx != test_dataset.class_to_idx:
        raise ValueError("Training and test class mappings do not match!")

    # Create stratified training and validation indices

    indices = list(range(len(train_dataset)))
    targets = train_dataset.targets

    train_indices, val_indices = train_test_split(
        indices,
        test_size=0.2,
        random_state=random_state,
        stratify=targets
    )

    # Create training and validation subsets

    train_subset = Subset(train_dataset, train_indices)
    val_subset = Subset(train_dataset, val_indices)

    # Create DataLoaders

    train_loader = DataLoader(
        train_subset,
        batch_size=batch_size,
        shuffle=True
    )

    val_loader = DataLoader(
        val_subset,
        batch_size=batch_size,
        shuffle=False
    )

    test_loader = DataLoader(
        test_dataset,
        batch_size=batch_size,
        shuffle=False
    )

    # Store class information

    class_names = train_dataset.classes
    class_to_idx = train_dataset.class_to_idx
    num_classes = len(class_names)

    return (
        train_loader,
        val_loader,
        test_loader,
        class_names,
        class_to_idx,
        num_classes
    )
