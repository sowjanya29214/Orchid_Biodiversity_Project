
import pandas as pd


# Load and clean orchid dataset
def load_orchid_data():

    file_path = "data/raw/mediterranean_orchids_final_traits_endemicity.csv"

    df = pd.read_csv(file_path)

    # Remove columns with no usable information
    df = df.drop(columns=["endemicity", "yearLastSeen"])

    # Remove extra spaces from text columns
    text_columns = df.select_dtypes(include=["object", "str"]).columns

    for column in text_columns:
        df[column] = df[column].str.strip()

    return df


# Generate missing values report
def get_missing_values_report(df):

    missing_count = df.isnull().sum()

    report = pd.DataFrame({
        "Column": missing_count.index,
        "Missing_Count": missing_count.values,
        "Missing_Percentage": (
            missing_count.values / len(df) * 100
        ).round(2)
    })

    # Display only columns containing missing values
    report = report[report["Missing_Count"] > 0]

    # Sort by highest missing percentage
    report = report.sort_values(
        by="Missing_Percentage",
        ascending=False
    )

    return report


# Save cleaned orchid dataset
def save_cleaned_data(df):

    output_path = "data/processed/orchid_cleaned.csv"

    df.to_csv(output_path, index=False)

    print("Cleaned dataset saved successfully!")
    print("File:", output_path)
