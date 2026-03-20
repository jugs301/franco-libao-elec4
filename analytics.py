import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import os

# Set backend to 'Agg' for Docker compatibility
plt.switch_backend('Agg')

def load_data(filepath):
    """Responsibility: Data Acquisition"""
    if not os.path.exists(filepath):
        raise FileNotFoundError(f"Missing {filepath}. Ensure it is in the same folder.")
    return pd.read_csv(filepath)

def create_combined_dashboard(df, output_dir="output"):
    """Responsibility: Data Visualization (Combined Dashboard with 6 Graphs)"""
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
    
    sns.set_theme(style="whitegrid")

    # Create a figure with a grid of 3 rows and 2 columns (Total 6 slots)
    fig, axes = plt.subplots(3, 2, figsize=(16, 20))
    fig.suptitle('Student Performance Comprehensive Analysis (6-Point Metric)', fontsize=24, fontweight='bold')

    # 1. KDE Plot (Top Left)
    sns.kdeplot(data=df, x='Exam_Score', fill=True, color="purple", ax=axes[0, 0])
    axes[0, 0].set_title('1. Score Density Distribution')

    # 2. Scatter Plot with Regression line (Top Right)
    sns.regplot(data=df, x='Hours_Studied', y='Exam_Score', scatter_kws={'alpha':0.3}, ax=axes[0, 1])
    axes[0, 1].set_title('2. Study Hours vs. Exam Score')

    # 3. Strip Plot (Middle Left)
    sns.stripplot(x='Parental_Involvement', y='Exam_Score', data=df, jitter=True, alpha=0.4, ax=axes[1, 0])
    axes[1, 0].set_title('3. Scores by Parental Involvement')

    # 4. Count Plot (Middle Right)
    sns.countplot(x='Internet_Access', data=df, hue='Internet_Access', palette="Set2", ax=axes[1, 1], legend=False)
    axes[1, 1].set_title('4. Internet Access Count')

    # 5. Bar Plot (Bottom Left)
    sns.barplot(x='Parental_Education_Level', y='Exam_Score', data=df, hue='Parental_Education_Level', palette="viridis", ax=axes[2, 0], legend=False)
    axes[2, 0].set_title('5. Avg Score by Education Level')
    axes[2, 0].tick_params(axis='x', rotation=45)

    # 6. NEW: Box Plot for Sleep Hours (Bottom Right)
    # We replaced the "axis off" command with a real graph
    sns.boxplot(x='Sleep_Hours', y='Exam_Score', data=df, palette="coolwarm", ax=axes[2, 1])
    axes[2, 1].set_title('6. Impact of Sleep Hours on Scores')

    # Adjust layout so titles don't overlap
    plt.tight_layout(rect=[0, 0.03, 1, 0.95])
    
    # Save the entire dashboard as ONE image
    save_path = f"{output_dir}/student_analysis_dashboard.png"
    plt.savefig(save_path)
    plt.close()

    print(f"Success! Dashboard with 6 graphs saved as: {save_path}")

if __name__ == "__main__":
    try:
        data = load_data("dataset.csv")
        create_combined_dashboard(data)
    except Exception as e:
        print(f"Error: {e}")