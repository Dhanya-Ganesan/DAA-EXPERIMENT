from flask import Flask, abort, jsonify, render_template, request
import importlib

app = Flask(__name__)

EXPERIMENTS = [
    {
        "slug": "interpolation_search",
        "title": "Implementation and Performance Analysis of Interpolation Search",
        "description": "Locate a target value in a sorted array using interpolation-based probing.",
        "template": "experiments/interpolation_search.html",
    },
    {
        "slug": "string_matching",
        "title": "Comparative Analysis of Naive, Rabin-Karp, and KMP Algorithms for String Matching",
        "description": "Compare multiple string-matching strategies on the same text and pattern.",
        "template": "experiments/string_matching.html",
    },
    {
        "slug": "mst",
        "title": "Implementation of Kruskal's and Prim's Algorithms for Minimum Spanning Tree",
        "description": "Construct an MST using both greedy graph algorithms and compare their results.",
        "template": "experiments/mst.html",
    },
    {
        "slug": "dijkstra",
        "title": "Implementation of Single Source Shortest Path Algorithm (Dijkstra's)",
        "description": "Compute the shortest path distance from a source vertex in a weighted graph.",
        "template": "experiments/dijkstra.html",
    },
    {
        "slug": "min_max_divide_conquer",
        "title": "To Find Min-Max Value by Applying Divide and Conquer Technique",
        "description": "Efficiently compute the minimum and maximum in a set of numbers.",
        "template": "experiments/min_max_divide_conquer.html",
    },
    {
        "slug": "matrix_chain_multiplication",
        "title": "Optimal Cost Computation in Matrix Chain Multiplication using DP Technique",
        "description": "Use dynamic programming to find the minimum multiplication cost for a chain of matrices.",
        "template": "experiments/matrix_chain_multiplication.html",
    },
    {
        "slug": "n_queens",
        "title": "Solving N-Queens Problem using Backtracking",
        "description": "Place N queens without conflicts using recursive backtracking.",
        "template": "experiments/n_queens.html",
    },
    {
        "slug": "tsp",
        "title": "Travelling Salesman Problem using Branch and Bound for Finding Optimal Path",
        "description": "Find the least-cost tour through all cities using branch and bound.",
        "template": "experiments/tsp.html",
    },
    {
        "slug": "bin_packing",
        "title": "Efficient Bin Packing using Approximation Algorithm",
        "description": "Pack items into the minimum number of bins with a first-fit decreasing heuristic.",
        "template": "experiments/bin_packing.html",
    },
    {
        "slug": "quick_sort_randomized",
        "title": "Improving Quick Sort Efficiency using Randomized Algorithm",
        "description": "Use randomized pivot selection to improve quick sort behavior on varied inputs.",
        "template": "experiments/quick_sort_randomized.html",
    },
]


@app.route("/")
def home():
    return render_template("index.html", experiments=EXPERIMENTS)


@app.route("/experiment/<slug>")
def experiment_page(slug):
    experiment = next((item for item in EXPERIMENTS if item["slug"] == slug), None)
    if not experiment:
        abort(404)
    return render_template(experiment["template"], experiment=experiment)


@app.route("/api/experiment/<slug>", methods=["POST"])
def run_experiment(slug):
    experiment = next((item for item in EXPERIMENTS if item["slug"] == slug), None)
    if not experiment:
        return jsonify({"success": False, "output": "Experiment not found."}), 404

    payload = request.get_json(silent=True) or {}
    raw_input = payload.get("input", "")

    try:
        module = importlib.import_module(f"experiments.{slug}")
        result = module.solve(raw_input)
        return jsonify({"success": True, "output": result})
    except Exception as exc:
        return jsonify({"success": False, "output": str(exc)}), 400


if __name__ == "__main__":
    app.run(debug=True)
