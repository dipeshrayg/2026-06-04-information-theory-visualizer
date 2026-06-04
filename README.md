# Information Theory Visualizer

The Information Theory Visualizer is an interactive platform designed to help users understand and explore key concepts in Information Theory. Through dynamic visualizations, users can interact with concepts like Entropy, Mutual Information, and Conditional Entropy, gaining valuable insights into how these concepts are applied in real-world scenarios.

## Features

- **Dynamic Parameter Control**: Adjust parameters such as entropy thresholds and data sources using interactive sliders and dropdown menus.
- **Interactive Sankey Diagrams**: Visualize information flows and distributions with customizable Sankey diagrams.
- **Heatmap Visualizations**: Analyze variable relationships and dependencies through dynamic and interactive heatmaps.
- **User-Friendly Interface**: The application is designed with a modern and responsive interface, ensuring an engaging user experience.
- **Educational Utility**: Learn about the critical applications of Information Theory in practical scenarios.

## Technologies Used

- **Python**: Core programming language for data processing and visualization.
- **Pandas**: For data manipulation and preprocessing.
- **Plotly**: For creating high-quality, interactive visualizations.
- **HTML, CSS, and JavaScript**: Powering the interactive user interface.

## Project Structure

- **index.html**: Main entry point of the application, providing the user interface for controls and visualization areas.
- **styles.css**: Defines the visual design of the application, including a modern and clean layout using a blue and orange color palette.
- **data.py**: Handles data operations such as loading CSV files, preprocessing data, filtering based on entropy thresholds, and aggregating data.
- **visualizations.py**: Creates detailed Sankey diagrams and heatmaps using Plotly for interactive data visualization.
- **interactions.py**: Manages user interactions, dynamically updating visualizations based on user inputs.
- **requirements.txt**: Lists all Python dependencies required to run the project.

## How to Run the Project

1. **Clone the Repository**
   ```bash
   git clone <repository-url>
   cd information-theory-visualizer
   ```

2. **Install Dependencies**
   Ensure Python 3 and pip are installed on your system. Then install the required Python libraries by running:
   ```bash
   pip install -r requirements.txt
   ```

3. **Prepare a Data Directory**
   Place your datasets (CSV files) in the `data/` folder. Ensure the files contain the necessary columns (e.g., `source`, `target`, `value`, and `entropy`) for proper visualization.

4. **Run the Python Server**
   Start a simple HTTP server to serve the application. Use Python's built-in HTTP server:
   ```bash
   python -m http.server 8000
   ```

5. **Access the Application**
   Open your web browser and navigate to [http://localhost:8000](http://localhost:8000) to access the application.

## Using the Application

- **Choose a Data Source**: Use the dropdown menu to switch between datasets and explore different data scenarios.
- **Adjust Entropy Threshold**: Drag the slider to change the entropy threshold and observe how the visualizations update dynamically.
- **Toggle Visualizations**: Experiment with different visualization types, such as Sankey diagrams and heatmaps, to explore the relationships and distributions within your data.

## Demonstrated Concepts

This project explores key concepts in Information Theory:

1. **Entropy**: Measure the uncertainty or unpredictability in a dataset.
2. **Mutual Information**: Quantify the amount of information one random variable contains about another.
3. **Conditional Entropy**: Understand the uncertainty remaining about one variable given knowledge of another.

The visualizations are designed to help users develop an intuitive understanding of these concepts by enabling interactive exploration.

## Example Visualizations

### Sankey Diagram
Illustrates the flow of information between sources and targets, with widths proportional to the flow rates.

![Sankey Diagram](resources/sankey_example.png)

### Heatmap
Displays a matrix of values representing the relationships between variables.

![Heatmap](resources/heatmap_example.png)

## Contributing

Contributions are welcome! If you'd like to contribute, please fork the repository, make your changes, and submit a pull request.

For issues and feature requests, please use the [GitHub Issues](https://github.com/your-repo/issues) page.

---

Happy exploring!