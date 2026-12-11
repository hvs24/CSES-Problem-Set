total=dict([('advanced_techniques',25), ('constr_problems',8), ('graph_algorithms',36), ('additional_problemsI',30), 
            ('range_queries',25), ('bitwise_ops',11), ('introductory_problems',24), ('dynamic_programming',23), 
            ('interactive_problems',6),('slidingWindowProblems',11), ('advanced_graphProblems',28), 
            ('counting_problems',18), ('string_algorithms',21), ('maths',37), ('tree_algorithms',16), 
            ('geometry',16), ('additional_problemsII',30), ('sorting_searching',35),('total_solved',400)])

import os
import json

def count_blobs(total):
    root = os.path.dirname(os.path.abspath(__file__))

    directories = {}
    actual_total = 0

    for directory, expected in total.items():
        if directory == "total_solved":
            continue

        path = os.path.join(root, directory)

        count = 0
        if os.path.isdir(path):
            count = sum(
                1 for j in os.listdir(path)
                if os.path.isfile(os.path.join(path, j))
                and j.endswith(".py")
            )

        directories[directory] = f"{count}/{expected}"
        actual_total += count

    directories["total_solved"] = (
        f"{actual_total}/{total['total_solved']}"
    )

    return directories


if __name__ == "__main__":
    jsonvalues = count_blobs(total)

    with open("progress.json", "w", encoding="utf-8") as f:
        json.dump(jsonvalues, f, indent=4)

    