import pandas as pd

# Load our dataset
data = pd.read_csv(
    "dataset/SMSSpamCollection",
    sep="\t",
    header=None,
    names=["label", "message"]
)

# Display first 5 messages
print(data.head())

# Check dataset information
print("\nDataset shape:")
print(data.shape)

# Count spam and genuine messages
print("\nMessage distribution:")
print(data["label"].value_counts())