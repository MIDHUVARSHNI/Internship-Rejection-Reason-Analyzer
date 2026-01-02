from src import analyzer
import os

def make_bar_chart(counts: dict, outpath: str):
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt

    # sort counts by value descending
    items = sorted(counts.items(), key=lambda x: x[1], reverse=True)
    categories = [i[0] for i in items]
    values = [i[1] for i in items]

    plt.figure(figsize=(10, 6))
    bars = plt.bar(categories, values, color='tab:blue')
    plt.xticks(rotation=45, ha='right')
    plt.ylabel('Count')
    plt.title('Counts of Rejection Reasons')
    # annotate bars
    for b in bars:
        h = b.get_height()
        plt.annotate(str(int(h)), xy=(b.get_x() + b.get_width() / 2, h), xytext=(0, 3), textcoords='offset points', ha='center', va='bottom')

    plt.tight_layout()
    plt.savefig(outpath)
    plt.close()


if __name__ == '__main__':
    base = os.path.abspath(os.path.dirname(__file__))
    input_csv = os.path.join(base, 'data', 'rejections.csv')
    output_csv = os.path.join(base, 'output', 'classified.csv')
    chart_path = os.path.join(base, 'output', 'bar_chart.png')
    os.makedirs(os.path.dirname(output_csv), exist_ok=True)
    analyzer.classify_csv(input_csv, output_csv)
    # Print a short summary of results and build chart
    import csv
    counts = {}
    with open(output_csv, newline='', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for r in reader:
            counts[r['category']] = counts.get(r['category'], 0) + 1

    print('Classification counts:')
    for c, n in counts.items():
        print(f"  {c}: {n}")

    try:
        make_bar_chart(counts, chart_path)
        print('\nSample classifications written to', output_csv)
        print('Bar chart written to', chart_path)
    except ModuleNotFoundError:
        print('\nMatplotlib is not installed in the current environment; skipping chart generation.')
        print('To enable chart generation, install matplotlib (pip install matplotlib) and re-run the script.')
