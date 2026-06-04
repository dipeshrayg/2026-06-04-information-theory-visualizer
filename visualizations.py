# -*- coding: utf-8 -*-

import plotly.graph_objects as go
import pandas as pd

def create_sankey_diagram(df, source_col, target_col, value_col, title="Sankey Diagram"):
    """
    Create a Sankey diagram from the provided DataFrame.

    Args:
        df (pd.DataFrame): Input DataFrame containing the data.
        source_col (str): Column name for the source nodes.
        target_col (str): Column name for the target nodes.
        value_col (str): Column name for the values.
        title (str): Title of the Sankey diagram.

    Returns:
        go.Figure: Plotly Figure object representing the Sankey diagram.
    """
    try:
        # Ensure columns exist
        if source_col not in df.columns or target_col not in df.columns or value_col not in df.columns:
            raise ValueError("One or more specified columns are not in the DataFrame.")

        # Convert source and target columns to categorical data
        df[source_col] = df[source_col].astype('category')
        df[target_col] = df[target_col].astype('category')

        # Create mappings for source and target labels
        source_mapping = dict(enumerate(df[source_col].cat.categories))
        target_mapping = dict(enumerate(df[target_col].cat.categories, start=len(source_mapping)))

        # Map source and target columns to integers
        df['source'] = df[source_col].cat.codes
        df['target'] = df[target_col].cat.codes + len(source_mapping)

        # Create Sankey diagram
        sankey = go.Figure(
            data=[
                go.Sankey(
                    node=dict(
                        pad=15,
                        thickness=20,
                        line=dict(color="black", width=0.5),
                        label=list(source_mapping.values()) + list(target_mapping.values()),
                        color=["#1f77b4", "#ff7f0e", "#ffbb78", "#aec7e8"]
                    ),
                    link=dict(
                        source=df['source'],
                        target=df['target'],
                        value=df[value_col]
                    )
                )
            ]
        )

        sankey.update_layout(title_text=title, font_size=10)
        return sankey

    except Exception as e:
        print(f"Error creating Sankey diagram: {e}")
        return None

def create_heatmap(matrix, x_labels, y_labels, title="Heatmap"):
    """
    Create a heatmap visualization.

    Args:
        matrix (list of list of float): 2D matrix of values for the heatmap.
        x_labels (list of str): Labels for the x-axis.
        y_labels (list of str): Labels for the y-axis.
        title (str): Title of the heatmap.

    Returns:
        go.Figure: Plotly Figure object representing the heatmap.
    """
    try:
        if not matrix or not x_labels or not y_labels:
            raise ValueError("Matrix and labels must not be empty.")

        heatmap = go.Figure(
            data=go.Heatmap(
                z=matrix,
                x=x_labels,
                y=y_labels,
                colorscale='Viridis',
                colorbar=dict(title="Value")
            )
        )

        heatmap.update_layout(
            title=title,
            xaxis=dict(title="X-axis"),
            yaxis=dict(title="Y-axis")
        )

        return heatmap

    except Exception as e:
        print(f"Error creating heatmap: {e}")
        return None

# Example usage (for testing purposes):
if __name__ == "__main__":
    # Example for Sankey diagram
    sankey_data = pd.DataFrame({
        'Source': ['A', 'A', 'B', 'B'],
        'Target': ['X', 'Y', 'X', 'Y'],
        'Value': [8, 4, 2, 8]
    })

    sankey_fig = create_sankey_diagram(sankey_data, 'Source', 'Target', 'Value')
    if sankey_fig:
        sankey_fig.show()

    # Example for Heatmap
    heatmap_matrix = [
        [1, 20, 30],
        [50, 1, 60],
        [30, 60, 1]
    ]
    x_labels = ['A', 'B', 'C']
    y_labels = ['X', 'Y', 'Z']

    heatmap_fig = create_heatmap(heatmap_matrix, x_labels, y_labels)
    if heatmap_fig:
        heatmap_fig.show()