from flask import Flask, request, jsonify
import pandas as pd
import os
import json

app = Flask(__name__)

# Example dummy data for visualizations
data_sources = {
    "data1": "data/dataset1.csv",
    "data2": "data/dataset2.csv",
    "data3": "data/dataset3.csv"
}

def load_data(file_path):
    try:
        data = pd.read_csv(file_path)
        return data
    except Exception as e:
        print(f"Error loading data: {e}")
        return pd.DataFrame()

@app.route('/data', methods=['GET'])
def get_filtered_data():
    source = request.args.get('source', "data1")
    threshold = float(request.args.get('threshold', 0.5))

    if source not in data_sources:
        return jsonify({"error": "Invalid data source"}), 400

    file_path = data_sources[source]

    if not os.path.exists(file_path):
        return jsonify({"error": "Data source file not found"}), 404

    df = load_data(file_path)

    # Apply entropy filter
    if "entropy" in df.columns:
        df = df[df["entropy"] >= threshold]
    else:
        return jsonify({"error": "No 'entropy' column in dataset"}), 400

    # Prepare Sankey data
    if "source" in df.columns and "target" in df.columns and "value" in df.columns:
        sankey_data = {
            "nodes": list(pd.concat([df["source"], df["target"]]).unique()),
            "links": {
                "source": df["source"].map(lambda x: list(pd.concat([df["source"], df["target"]]).unique()).index(x)).tolist(),
                "target": df["target"].map(lambda x: list(pd.concat([df["source"], df["target"]]).unique()).index(x)).tolist(),
                "value": df["value"].tolist()
            },
            "node_colors": ["#1f77b4" for _ in range(len(pd.concat([df["source"], df["target"]]).unique()))],
            "link_colors": ["rgba(31, 119, 180, 0.6)" for _ in range(len(df))]
        }

        return jsonify(sankey_data)

    # Prepare Heatmap data
    elif "x" in df.columns and "y" in df.columns and "value" in df.columns:
        heatmap_data = {
            "x": df["x"].unique().tolist(),
            "y": df["y"].unique().tolist(),
            "values": df.pivot_table(index="y", columns="x", values="value").fillna(0).values.tolist()
        }

        return jsonify(heatmap_data)

    return jsonify({"error": "Unsupported data format"}), 400

if __name__ == '__main__':
    app.run(debug=True, port=5000)