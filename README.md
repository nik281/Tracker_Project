# Flask Form Application

This project is a simple Flask web application that replicates a form for project management. The form allows users to input various details related to a project, including project ID, project name, module name, developer name, iteration, configuration count, start and end dates, unit test document status, and bug counts.

## Project Structure

```
flask-form-app
├── app.py                # Main entry point of the Flask application
├── templates
│   └── form.html        # HTML form template
├── static
│   └── styles.css       # CSS styles for the form
├── requirements.txt      # List of dependencies
└── README.md             # Project documentation
```

## Requirements

To run this application, you need to have Python installed on your machine. You also need to install the required packages listed in `requirements.txt`.

## Installation

1. Clone the repository or download the project files.
2. Navigate to the project directory.
3. Create a virtual environment (optional but recommended):
   ```
   python -m venv venv
   ```
4. Activate the virtual environment:
   - On Windows:
     ```
     venv\Scripts\activate
     ```
   - On macOS/Linux:
     ```
     source venv/bin/activate
     ```
5. Install the required packages:
   ```
   pip install -r requirements.txt
   ```

## Running the Application

To run the Flask application, execute the following command in your terminal:
```
python app.py
```

The application will start, and you can access it in your web browser at `http://127.0.0.1:5000`.

## Usage

Fill out the form with the required information and submit it. The application will process the form data and display appropriate messages based on the input.

## License

This project is open-source and available under the MIT License.