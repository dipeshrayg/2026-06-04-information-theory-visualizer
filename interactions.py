# -*- coding: utf-8 -*-

from visualizations import create_sankey_diagram, create_heatmap
from data import load_data, preprocess_data, filter_data_by_entropy
import plotly.io as pio

# Define the state dict to hold user inputs and current visualization settings
state = {
    "data_source": "data1",
    "entropy_threshold": 0.5,
    "current_visualization": "sankey"
}

def handle_data_source_change(new_data_source):
    """
    Handles the event when the data source dropdown is changed.
    Updates the data source in the state and refreshes the visualization.

    Args:
        new_data_source (str): Selected data source.
    """
    state["data_source"] = new_data_source
    update_visualization()

def handle_entropy_slider_change(new_entropy):
    """
    Handles the event when the entropy slider is moved.
    Updates the entropy threshold in the state and refreshes the visualization.

    Args:
        new_entropy (float): New entropy threshold value.
    """
    state["entropy_threshold"] = new_entropy
    update_visualization()

def update_visualization():
    """
    Updates the visualization based on the current state.
    Switches between Sankey diagram and heatmap depending on the current visualization type.
    """
    # Load and process data
    data_file_path = f"data/{state['data_source']}.csv"
    data = load_data(data_file_path)
    data = preprocess_data(data)

    # Filter data by entropy threshold
    filtered_data = filter_data_by_entropy(data, state["entropy_threshold"])

    if state["current_visualization"] == "sankey":
        sankey = create_sankey_diagram(
            filtered_data,
            source_col="source",
            target_col="target",
            value_col="value",
            title="Sankey Diagram"
        )
        if sankey:
            pio.write_html(sankey, file="sankey_diagram.html", auto_open=False)

    elif state["current_visualization"] == "heatmap":
        # Generate heatmap data (dummy example, normally derived from data)
        x_labels = ["X1", "X2", "X3"]
        y_labels = ["Y1", "Y2", "Y3"]
        matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]

        heatmap = create_heatmap(matrix, x_labels, y_labels, title="Heatmap")
        if heatmap:
            pio.write_html(heatmap, file="heatmap.html", auto_open=False)

# Example usage (for demonstration purposes only)
if __name__ == "__main__":
    # Simulate interactions
    print("Initial State:", state)

    # User changes data source
    handle_data_source_change("data2")
    print("State after changing data source:", state)

    # User moves entropy slider
    handle_entropy_slider_change(0.7)
    print("State after moving entropy slider:", state)

    # Switch visualization type to heatmap
    state["current_visualization"] = "heatmap"
    update_visualization()
    print("State after switching to heatmap:", state)