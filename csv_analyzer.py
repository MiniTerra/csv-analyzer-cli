
import argparse, json, os, csv, statistics
class CSVAnalyzer:
    def __init__(self, input_file, output_file = None, export_json = False, column = None):
        self.input_file = input_file
        self.output_file = output_file
        self.export_json = export_json
        self.column = column

    def analyze(self):

        try:
            with open(self.input_file, "r") as f:
                reader = csv.reader(f)
                rows = list(reader)

            if not rows:
                print("CSV file is empty")
                return

            headers = rows[0]
            data_rows = rows[1:]

            columns = {}

            for header in headers:
                columns[header] = []

            for row in data_rows:
                for i, value in enumerate(row):
                    header = headers[i]
                    columns[header].append(value)

            numeric_columns = {}

            for header, values in columns.items():
                numeric_values = []
                for v in values:
                    try:
                        numeric_values.append(float(v))

                        if numeric_values:
                            numeric_columns[header] = numeric_values

                    except ValueError:
                        continue

            if self.column:
                if self.column in numeric_columns:
                    numeric_columns = {
                        self.column: numeric_columns[self.column]
                    }
                else:
                    print(f"Column '{self.column}' not found or not numeric.")
                    return

            report = {
                "total_rows": len(data_rows),
                "columns": headers,
                "statistics": {}
            }

            for header, values in numeric_columns.items():
                average = sum(values) / len(values)
                minimum = min(values)
                maximum = max(values)
                median = statistics.median(values)

                report["statistics"][header] = {
                    "average": average,
                    "minimum": minimum,
                    "maximum": maximum,
                    "median": median
                }

            print("\n===== CSV ANALYSIS REPORT =====")
            print("Columns:", ", ".join(report["columns"]))
            print(f"Total rows: {report['total_rows']}")

            for column, stats in report["statistics"].items():
                print(f"\nColumn: {column}")
                print(f"  Average: {stats['average']:.2f}")
                print(f"  Min: {stats['minimum']}")
                print(f"  Max: {stats['maximum']}")
                print(f"  Median: {stats['median']}")

            if self.output_file:
                with open(self.output_file, "w") as o:
                    o.write("===== CSV ANALYSIS REPORT =====\n")
                    o.write(f"Total rows: {report['total_rows']}\n")
                    o.write("Columns: " + ", ".join(report["columns"]) + "\n")

                    for column, stats in report["statistics"].items():
                        o.write(f"\nColumn: {column}\n")
                        o.write(f"  Average: {stats['average']}\n")
                        o.write(f"  Min: {stats['minimum']}\n")
                        o.write(f"  Max: {stats['maximum']}\n")
                        o.write(f"  Median: {stats['median']}\n")

                print(f"\nReport saved to {self.output_file}")

            if self.export_json:
                json_filename = os.path.join("example", "csv_analysis.json")
                if self.output_file:
                    json_filename = self.output_file.replace(".txt", ".json")

                with open(json_filename, "w") as j:
                    json.dump(report, j, indent = 4)

                print(f"JSON report saved to {json_filename}")

        except FileNotFoundError:
            print(f"The file {self.input_file} has not been found.")

        except Exception as e:
            print("Something went wrong:", e)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description = "Analyze a CSV file.")
    parser.add_argument("input_file", help = "Path to CSV file")
    parser.add_argument("--output", help = "Optional output file")
    parser.add_argument("--json",action = "store_true" , help = "Export as JSON file")
    parser.add_argument("--column", help = "Abalyze only a specific column")

    args = parser.parse_args()

    analyzer = CSVAnalyzer(args.input_file, args.output, args.json, args.column)
    analyzer.analyze()
