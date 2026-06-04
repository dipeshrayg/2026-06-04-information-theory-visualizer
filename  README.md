# Information Theory Visualizer

This project provides an interactive platform to explore and understand key concepts in information theory through visualizations. Key topics include Entropy, Mutual Information, Conditional Entropy, and their applications in various data contexts. The visualizer allows users to manipulate parameters and observe the effects on visualizations in real-time.

## Features

- **Interactive Sankey Diagrams**: Explore flow-based visualizations of information transfer and distribution.
- **Heatmap Visualizations**: Visualize relationships and dependencies between variables using a heatmap.
- **Dynamic Parameter Control**: Use sliders and dropdown menus to change parameters like entropy thresholds and data sources.
- **Applications Highlight**: Understand how information theory concepts are applied in real-world scenarios.
- **Modern UI**: The interface is built with a clean, responsive design using Plotly and custom CSS styles.

## Technologies Used

- **Python**: Core programming language for data processing and visualization.
- **Pandas**: Efficient data manipulation and transformation.
- **Matplotlib & Plotly**: For creating high-quality and interactive visualizations.
- **HTML, CSS, and JavaScript**: For building an interactive web interface.

## Project Structure

The project is organized into the following files:

- **index.html**: 
  - The main entry point of the application.
  - Contains controls for user input and areas for displaying the visualizations.

- **styles.css**: 
  - Provides styling for the application, including the color palette (blue and orange), typography (Open Sans), and layout.

- **data.py**: 
  - Handles data loading and manipulation.
  - Includes functions to load CSV files, preprocess data, filter by entropy thresholds, and aggregate data.

- **visualizations.py**: 
  - Responsible for creating visualizations.
  - Includes functions to generate Sankey diagrams and heatmaps using Plotly.

- **interactions.py**: 
  - Manages user interactions like slider and dropdown inputs.
  - Updates visualizations dynamically as users interact with the controls.

## How to Run the Project

1. **Clone the Repository**
   ```bash
   git clone <repository-url>
   cd information-theory-visualizer
   ```

2. **Install Dependencies**
   Make sure you have Python 3 and pip installed. Install the required Python packages by running:
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the Python Server**
   Start a simple HTTP server to serve the `index.html` file. For example, you can use Python's built-in HTTP server:
   ```bash
   python -m http.server 8000
   ```

4. **Access the Application**
   Open your web browser and go to [http://localhost:8000](http://localhost:8000).

5. **Using the Application**
   - **Select Data Source**: Choose between different datasets to analyze and visualize.
   - **Adjust Entropy Threshold**: Use the slider to modify the threshold for filtering data.
   - **Toggle Visualizations**: Switch between Sankey diagram and heatmap visualizations to explore different aspects of the data.

   Each interaction will dynamically update the visualizations to reflect the chosen parameters.

## Example Usage

Here is a step-by-step walkthrough of the application:

1. **Open the web application**: Navigate to the project URL or open `index.html` in a browser.
2. **Choose a dataset**: Use the "Select Data Source" dropdown to select a dataset.
3. **Adjust entropy**: Move the entropy slider to see changes in the visualizations. The Sankey diagram or heatmap will dynamically update based on the selected entropy threshold and dataset.
4. **Switch visualizations**: In the `interactions.py` file, you can toggle between Sankey diagrams and heatmaps by updating the `current_visualization` key in the `state` dictionary.

## Example Visualizations
Below are examples of the visualizations you can generate:

- **Sankey Diagram**:
  ![Sankey Diagram Example](data/sankey_example.svg)

- **Heatmap**:
  ![Heatmap Example](data/heatmap_example.svg)

## Contributing

1. Fork the repository.
2. Create a new branch for your feature or bug fix:
   ```bash
   git checkout -b my-feature-branch
   ```
3. Commit your changes:
   ```bash
   git commit -m "Add my feature or fix"
   ```
4. Push your branch:
   ```bash
   git push origin my-feature-branch
   ```
5. Submit a pull request.

## License

This project is licensed under the MIT License. See the LICENSE file for details.

## Acknowledgements

Special thanks to the developers of Python, Pandas, Matplotlib, and Plotly for providing the tools to make this project possible.