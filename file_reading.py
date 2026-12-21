import json
from pathlib import Path

OBLIGATORY_ITEMS = {"element_type" : "linear_element",
                    "element_shape" : "rectangular",
                    "elements": 20,
                    "subdomains": None,
                    "material_k": None,}


def read_file(target_path_string: str) -> dict:
    """
    Function for reading data with specified template.
    
    Parameters:
    - target_path_string : path to the target file
    
    Returns:
    - Dictionary containing read data
    """

    target_path = Path(target_path_string)

    with open(target_path, "r", encoding="utf-8") as json_file:
        json_data = json.load(json_file)
    
    # Check if every necessary element is in JSON, otherwise fill it with default value if possible
    for item, default_value in OBLIGATORY_ITEMS.items():
        if item not in json_data.keys() and default_value is not None:
            print(f"Warning! '{item}' not found in given file - will be replaced with default value of {default_value}.")
            json_data[item] = OBLIGATORY_ITEMS[item]
        elif item not in json_data.keys() and default_value is None:
            raise ValueError(f"'{item}' not specified in given file.")

    return json_data



def save_file(solution_data: list[float], save_path_string: str) -> None:
    """
    Function for saving calculated solution as JSON file

    Parameters:
    - solution_data : List containing the solution data
    - save_path_str : Path to the file the data is suppose to be saved in,
      if it does not exist, it will be created
    """

    save_path = Path(save_path_string)

    # In order to save data as JSON it needs to be transformed into dictionary type
    solution_dict = {"data": solution_data}
    with open(save_path, "w", encoding="utf-8") as save_file:
        json.dump(solution_dict, save_file, indent=2)
