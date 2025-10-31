def create_visualization(data, analysis_results):
    import matplotlib.pyplot as plt
    import seaborn as sns

    # Set the aesthetic style of the plots
    sns.set_style("whitegrid")

    # Example visualization: Distribution of a specific column
    plt.figure(figsize=(10, 6))
    sns.histplot(data['column_name'], bins=30, kde=True)
    plt.title('Distribution of Column Name')
    plt.xlabel('Column Name')
    plt.ylabel('Frequency')
    plt.savefig('reports/figures/distribution_column_name.png')
    plt.close()

    # Example visualization: Correlation heatmap
    plt.figure(figsize=(12, 8))
    correlation_matrix = data.corr()
    sns.heatmap(correlation_matrix, annot=True, fmt=".2f", cmap='coolwarm')
    plt.title('Correlation Heatmap')
    plt.savefig('reports/figures/correlation_heatmap.png')
    plt.close()