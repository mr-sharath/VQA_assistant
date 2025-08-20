import subprocess
import os

def run_app():
    """
    Runs the Streamlit application.
    """
    # Get the directory of the current script
    script_dir = os.path.dirname(os.path.abspath(__file__))
    app_path = os.path.join(script_dir, "ui", "app.py")
    
    print(f"Starting Streamlit app from: {app_path}")
    
    command = ["streamlit", "run", app_path]
    
    try:
        subprocess.run(command, check=True)
    except FileNotFoundError:
        print("Error: 'streamlit' command not found.")
        print("Please make sure Streamlit is installed and in your PATH.")
    except Exception as e:
        print(f"An error occurred while trying to run the app: {e}")

if __name__ == "__main__":
    run_app()