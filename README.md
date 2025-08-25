# Car Yard File Processor

A Python script that demonstrates file handling operations with comprehensive error handling. This program manages a virtual "car yard" by reading, writing, and modifying a text file containing vehicle information.

## Features

- **Interactive Input**: Prompts the user for a filename
- **Robust Error Handling**: Comprehensive exception handling for file operations
- **File Operations**: 
  - Reads existing files (if available)
  - Creates new files when needed
  - Writes initial vehicle data
  - Appends emergency vehicles
  - Creates a modified version with vehicle descriptions
- **User Feedback**: Clear status messages for all operations

## Requirements

- Python 3.x (no external dependencies required)

## Usage

1. Run the script:
   ```
   python car_yard_processor.py
   ```

2. When prompted, enter a filename for your car yard data:
   ```
   Enter the name of the car yard file to read/write: my_car_yard.txt
   ```

3. The script will process the file and display status messages:
   - If the file doesn't exist, it will be created
   - Two regular vehicles will be added
   - Three emergency vehicles will be appended
   - A modified version with vehicle descriptions will be created

## Output Files

The script creates two files:

1. **Your specified filename**: Contains the basic vehicle list
   - Blue truck
   - Green jeep
   - Police car
   - Fire truck
   - Ambulance

2. **Modified version** (prefixed with "modified_"): Contains vehicles with descriptive tags
   - Blue truck [VEHICLE]
   - Green jeep [4x4]
   - Police car [LIGHTS]
   - Fire truck [FIRE]
   - Ambulance [MEDICAL]

## Error Handling

The script includes comprehensive error handling for:
- File not found errors (creates new files)
- Permission errors
- General I/O exceptions
- Encoding issues (uses UTF-8 for modified file)

All errors are caught and displayed with descriptive messages without crashing the program.

## Example

```
Enter the name of the car yard file to read/write: my_cars.txt
File not found. Creating a new car yard file...
I put 2 cars in the car yard!
Added 3 emergency vehicles!
Created 'modified_my_cars.txt' with text symbols!
```

## Code Structure

The script follows a logical sequence:
1. Request filename from user
2. Attempt to read existing file (or create new)
3. Write initial vehicle data
4. Append emergency vehicles
5. Read updated content
6. Modify vehicle descriptions
7. Write to modified output file

Each file operation is wrapped in try-except blocks for robust error handling.
