# AST parser turns the provided source code into a structured syntax tree.
# Entry point for the source from which the compiler will perform further operations.

import ast
import pathlib

def syntactical_parse(source):
        try:
            code = source
            parse = ast.parse

            if not isinstance(code, str):
                    raise TypeError("Source code must be an (non-empty) string.")

            elif code.strip() == code:
                        raise TypeError("(non-empty) string.")

            else:
                code = parse(code)
                return code
                
        except SyntaxError:
            raise
        
def syntactical_import(file):
        expected = ('.py', '.PY', '.txt')
        extension = pathlib.Path(file).suffix
        extension = extension

        if extension not in expected:
            raise TypeError("The file provided is not a (.py) or (.txt) file, and will not be compiled...")
        
        elif extension in expected:
            with open(file, 'r') as pyf:
                    return syntactical_parse(pyf.read())
                    
        else:
            raise FileNotFoundError("The file or directory could not be found.")
