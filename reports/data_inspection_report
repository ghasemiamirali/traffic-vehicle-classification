# Data Inspection Report
## Traffic Vehicle Classification

**Phase:** Data Inspection  
**Status:** Completed

---

## 1. Introduction

The purpose of this phase was to inspect the dataset, understand its structure, evaluate image properties, identify potential data quality issues, and check whether the dataset is suitable for the next stages of the project.

The dataset contains three main directories:

- `train`
- `test`
- `unclean`

Each directory contains subdirectories representing vehicle classes.

---

## 2. Dataset Overview

The dataset consists of 1,250 images distributed across three directories.

| Dataset | Number of Classes | Number of Images |
|---|---:|---:|
| Train | 8 | 400 |
| Test | 8 | 400 |
| Unclean | 9 | 450 |
| **Total** | **9 unique class names** | **1,250** |

### 2.1. Main Classes

The Train and Test directories contain the same eight vehicle classes:

1. ambulance
2. autobus
3. kamyun
4. kamyunet
5. minibus
6. savari
7. taxi
8. vanet

The Unclean directory contains these eight classes plus one additional class:

- neysan

The `neysan` class is not included in the main eight-class classification task. It will be treated separately during later stages of the project.

---

## 3. Class Distribution

The number of images in each class was inspected.

### 3.1. Train Dataset

| Class | Number of Images |
|---|---:|
| ambulance | 50 |
| autobus | 50 |
| kamyun | 50 |
| kamyunet | 50 |
| minibus | 50 |
| savari | 50 |
| taxi | 50 |
| vanet | 50 |
| **Total** | **400** |

### 3.2. Test Dataset

| Class | Number of Images |
|---|---:|
| ambulance | 50 |
| autobus | 50 |
| kamyun | 50 |
| kamyunet | 50 |
| minibus | 50 |
| savari | 50 |
| taxi | 50 |
| vanet | 50 |
| **Total** | **400** |

### 3.3. Unclean Dataset

| Class | Number of Images |
|---|---:|
| ambulance | 50 |
| autobus | 50 |
| kamyun | 50 |
| kamyunet | 50 |
| minibus | 50 |
| neysan | 50 |
| savari | 50 |
| taxi | 50 |
| vanet | 50 |
| **Total** | **450** |

**Finding:**

Both Train and Test datasets are perfectly balanced. Each of the eight main classes contains exactly 50 images.

The Unclean dataset also contains 50 images per class.

---

## 4. Image Properties

Image properties were inspected using the Python Pillow library.

### 4.1. Image Dimensions

The images do not have a fixed resolution. Different images have different widths and heights.

| Property | Train | Test | Unclean |
|---|---:|---:|---:|
| Total Images | 400 | 400 | 450 |
| Unique Image Sizes | 284 | 283 | 331 |
| Minimum Width | 120 | 126 | 120 |
| Maximum Width | 545 | 508 | 478 |
| Minimum Height | 156 | 166 | 168 |
| Maximum Height | 870 | 881 | 938 |

**Finding:**

Image dimensions vary significantly across the dataset.

Therefore, images will need to be resized to a consistent resolution during the Data Preparation phase.

### 4.2. Image Formats

All images were inspected to identify their file formats.

| Dataset | Image Format |
|---|---|
| Train | 400 JPEG |
| Test | 400 JPEG |
| Unclean | 450 JPEG |

**Finding:** All 1,250 images are in JPEG format.

### 4.3. Color Modes

The color mode of every image was inspected.

| Dataset | Color Mode |
|---|---|
| Train | 400 RGB |
| Test | 400 RGB |
| Unclean | 450 RGB |

**Finding:** All images use the RGB color mode. No grayscale or other color modes were found.

---

## 5. Corrupted Image Detection

All images were checked using Pillow's `verify()` method to identify files that could not be structurally verified.

| Dataset | Total Images | Corrupted Images |
|---|---:|---:|
| Train | 400 | 0 |
| Test | 400 | 0 |
| Unclean | 450 | 0 |
| **Total** | **1,250** | **0** |

**Finding:**

No corrupted images were detected.

Note: The `verify()` method checks the structural integrity of image files. It does not guarantee that every image is visually correct or properly labeled.

---

## 6. Visual Inspection

A visual inspection was performed by randomly selecting images from the class directories.

- Five random images were inspected from each of the eight Train classes.
- Five random images were inspected from each of the nine Unclean classes.
- Five additional images from the Train `ambulance` class were inspected separately.

The inspected images appeared visually acceptable.

**Finding:**

No obvious visual problems were identified in the inspected samples.

However, this was a sample-based inspection, not a complete manual inspection of all 1,250 images.

---

## 7. Duplicate Image Detection

Exact duplicate detection was performed using MD5 hashing.

This method compares the file contents rather than the filenames.

### 7.1. Duplicates Within Train and Test

| Check | Result |
|---|---:|
| Duplicate groups inside Train | 0 |
| Duplicate groups inside Test | 0 |
| Exact duplicates between Train and Test | 0 |

**Finding:**

There are no exact duplicate images within Train or Test, and no exact duplicates shared between these two datasets.

### 7.2. Duplicates in Unclean

The Unclean dataset contains 450 unique image hashes.

Therefore, no exact duplicate images were found inside Unclean.

### 7.3. Unclean vs. Train

A total of 16 images were found in both Unclean and Train.

- 15 images have matching class labels.
- 1 image has different class labels.

The different-label case is:

| Dataset | Class | Filename |
|---|---|---|
| Train | vanet | 214844236.jpg |
| Unclean | neysan | 214844236.jpg |

After visually inspecting this image, it was determined that the labeling difference may be related to the classification taxonomy.

The vehicle is a type of pickup truck associated with Nissan, so the two labels may reflect different levels of class specificity.

**Decision:** This case will be documented as a potential label inconsistency or taxonomy ambiguity. It will not automatically be considered an incorrect label.

### 7.4. Unclean vs. Test

A total of 8 images were found in both Unclean and Test.

- All 8 images have matching class labels.
- No label mismatches were detected.

**Finding:**

Unclean shares some exact images with Train and Test. However, these overlaps do not indicate duplicates between Train and Test themselves.

The Unclean dataset will remain separate and will not be directly used for model training.

---

## 8. Class Consistency

The class directories in Train and Test were compared.

**Result:**

- Both datasets contain exactly the same eight classes.
- No missing classes were found.
- No additional classes were found in either dataset.

This confirms that the Train and Test datasets have consistent class structures.

---

## 9. Minimum Number of Labeled Samples

The project requires at least 12 labeled samples.

The number of images in each Train class was checked against this requirement.

| Class | Available Samples | Requirement | Status |
|---|---:|---:|---|
| ambulance | 50 | 12 | OK |
| autobus | 50 | 12 | OK |
| kamyun | 50 | 12 | OK |
| kamyunet | 50 | 12 | OK |
| minibus | 50 | 12 | OK |
| savari | 50 | 12 | OK |
| taxi | 50 | 12 | OK |
| vanet | 50 | 12 | OK |

**Finding:**

All eight classes satisfy the minimum sample requirement.

---

## 10. Non-Image File Detection

All class directories in Train, Test, and Unclean were checked for files with unsupported or non-image extensions.

**Result:**

No non-image files were found inside the class directories.

All files inspected in these directories had recognized image extensions.

---

## 11. Summary of Findings

The following table summarizes the results of the Data Inspection phase.

| Inspection Item | Result |
|---|---|
| Dataset structure | Valid |
| Train images | 400 |
| Test images | 400 |
| Unclean images | 450 |
| Main classes | 8 |
| Class distribution | Balanced |
| Image format | JPEG |
| Color mode | RGB |
| Image dimensions | Variable |
| Corrupted images | None detected |
| Non-image files | None found |
| Duplicate groups inside Train | None |
| Duplicate groups inside Test | None |
| Train-Test exact duplicates | None |
| Unclean-Train overlap | 16 images |
| Unclean-Test overlap | 8 images |
| Class consistency between Train and Test | Confirmed |
| Minimum sample requirement | Satisfied |
| Visual inspection | Sample-based inspection completed |

---

## 12. Important Observations and Decisions

Based on the inspection results, the following decisions were made:

1. The eight main vehicle classes will be used for the classification task.
2. The `neysan` class will remain separate from the main classification task and will be considered during the Unclean data analysis.
3. No images will be removed at this stage because no structurally corrupted images or non-image files were detected.
4. The `vanet` and `neysan` labeling difference will be documented as a potential taxonomy ambiguity.
5. The Unclean dataset will remain separate from the training and testing pipeline.
6. All images will be resized to a consistent resolution during Data Preparation.
7. The Test dataset will be kept separate for final model evaluation.

---

## 13. Conclusion

The Data Inspection phase has been completed.

The inspection confirmed that the dataset has a consistent directory structure, balanced class distributions, valid image formats, RGB color modes, and no detected corrupted images.

No exact duplicates were found between Train and Test, although some images overlap with the Unclean dataset.

The main issue identified was a potential labeling ambiguity between `vanet` and `neysan`, which has been documented for further consideration.

Overall, the Train and Test datasets appear suitable for proceeding to the next phase.

**Next Phase: Data Preparation**

The next phase will focus on preparing the images and datasets for deep learning, including image transformations, resizing, dataset creation, and DataLoader preparation.