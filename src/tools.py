import sys
import io

def execute_python_code(code_string: str) -> str:
    """
    Takes a string of Python code, executes it locally,
    and returns the console output or the error message.
    """
    # Redirect standard console output (print statements) to a temporary string buffer
    old_stdout = sys.stdout
    redirected_output = sys.stdout = io.StringIO()
    
    # Local environment dictionary so any variables/dataframes created stay separated
    local_vars = {}
    
    try:
        # Securely execute the code string provided by the AI agent
        exec(code_string, globals(), local_vars)
        
        # Restore the original system console output
        sys.stdout = old_stdout
        
        # Capture whatever text the script printed to the screen
        output = redirected_output.getvalue()
        
        # If the code ran successfully but didn't use any print statements
        return output if output.strip() else "Code executed successfully with no console output."
        
    except Exception as e:
        # If the code crashed, restore the system output and catch the error
        sys.stdout = old_stdout
        return f"ERROR during execution: {str(e)}"