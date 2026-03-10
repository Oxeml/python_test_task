import json
import sys

def fill_values(tests, values_map):
    #Recursively walks through the test structure and fills the 'value' field
    for test in tests:
        # Fill value if ID exists in our map
        test_id = test.get("id")
        if test_id in values_map:
            test["value"] = values_map[test_id]
        
        # Recurse if there are nested 'values'
        if "values" in test:
            fill_values(test["values"], values_map)

def main():
    # quick check of argvs
    if len(sys.argv) < 4:
        print("Usage: python (py) task3.py <values.json> <tests.json> <report.json>")
        return

    values_path = sys.argv[1]
    tests_path = sys.argv[2]
    report_path = sys.argv[3]

    try:
        # Load values and convert to a dict
        with open(values_path, 'r') as f:
            values_data = json.load(f)
            values_map = {item['id']: item['value'] for item in values_data['values']}

        # Load tests structure
        with open(tests_path, 'r') as f:
            tests_data = json.load(f)

        # Process the structure
        if "tests" in tests_data:
            fill_values(tests_data["tests"], values_map)

        # Write result to report.json
        with open(report_path, 'w') as f:
            json.dump(tests_data, f, indent=2)
            
        print(f"Successfully generated {report_path}")

    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    main()
