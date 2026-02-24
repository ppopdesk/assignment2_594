# AI vs Human Scientific Text Classification


## Dataset

Download the raw dataset from Kaggle:
- **Dataset URL**: https://www.kaggle.com/datasets/barkataliarbab/ai-vs-human-scientific-text-dataset
- **File**: `AIGTxt.xlsx`

Place the `AIGTxt.xlsx` file in the project root directory.

## Setup and Installation

### Prerequisites
- Python 3.7+
- pip

### Install Dependencies

Install following required packages to run process_data.py:

```bash
pip install pandas scikit-learn numpy
```

## Data Processing

Processed data is already available in the repo as `train.csv` and `test.csv`. But if you want reproducability follow the below instructions:

### Step 1: Process Raw Data

Run the data processing script to prepare the dataset:

```bash
python process_data.py
```

**What this script does:**
- Loads `AIGTxt.xlsx`
- Filters to Computer Science and Artificial Intelligence domain
- Removes the "Mixed Text" column
- Randomly samples rows
- Creates a balanced dataset (50% ChatGPT-generated, 50% Human-generated) via coin flips
- Splits into 80% train and 20% test sets with stratification
- Outputs: `train.csv` and `test.csv`

### Step 2: Upload to Kaggle

1. Import notebook `model-training-analysis.ipynb` to Kaggle.
2. Upload the generated datasets `train.csv` and `test.csv` to Kaggle under datasets.
3. Note the dataset paths and other filepaths in the code (e.g., `datasets/your-username/test-train-dataset`). CHANGE IT!!!

### Step 3: Execute the Notebook

Run the notebook kernel. The notebook will:

1. **Load Data**: Import train/test datasets
2. **Prepare Data**: Create HuggingFace datasets and tokenize with DistilRoBERTa
3. **Train Model**: Fine-tune DistilRoBERTa-base for binary classification
4. **Evaluate**: Test model performance and generate metrics
5. **Analyze Results**: Include detailed error analysis and bias detection

## Troubleshooting

### Issues with PyArrow and Datasets

If you encounter errors with `pyarrow==15.0.2` or `datasets==2.19.1`:

**Option 1: Reinstall Dependencies**
```bash
pip uninstall -y pyarrow datasets
pip install pyarrow==15.0.2 datasets==2.19.1
```

**Option 2: In Kaggle Notebook**
Add a cell at the top of your notebook:
```python
!pip install --upgrade pyarrow==15.0.2 datasets==2.19.1
```

Then re-run the kernel.

### File Path Errors

If you get "file not found" errors:
- Verify dataset is attached in Kaggle notebook
- Check the exact path in Kaggle's file browser
- Update `train_path` and `test_path` in the notebook to match your dataset location

### CUDA/GPU Issues

If you want to use GPU acceleration:
- Ensure GPU is enabled in your Kaggle notebook settings
- Check GPU availability:
  ```python
  import torch
  print("CUDA available:", torch.cuda.is_available())
  ```

## Output Files

After running the notebook, you will get:

- `test_predictions_with_confidence.csv`: Model predictions on test set with confidence scores and bias flags
- `final_detector_model/`: Saved fine-tuned model and tokenizer

## Project Structure

```
Assignment3_code/
├── AIGTxt.xlsx                      # Raw dataset (download from Kaggle)
├── process_data.py                  # Data processing script
├── train.csv                        # Processed training data
├── test.csv                         # Processed test data
├── model-training-analysis.ipynb    # Main training and analysis notebook
├── requirements.txt                 # Python dependencies
└── README.md                        # This file
```

## Model Details

- **Base Model**: DistilRoBERTa-base
- **Task**: Binary classification (Human=0, ChatGPT-generated=1)
- **Training Epochs**: 3
- **Batch Size**: 16 (train), 32 (eval)
- **Learning Rate**: 2e-5
- **Max Sequence Length**: 256 tokens
