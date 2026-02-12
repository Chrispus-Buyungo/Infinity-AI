import sympy as sp
from sympy.integrals.manualintegrate import manualintegrate, integral_steps


class MathAI:

    def __init__(self):
        self.x, self.y, self.z = sp.symbols('x y z')

    # ---------------------------------
    # Detect math command
    # ---------------------------------
    def is_math_query(self, text):
        commands = ["diff", "int", "solve", "expand", "factor", "simplify"]
        return any(text.lower().startswith(cmd) for cmd in commands)

    # ---------------------------------
    # Main calculator
    # ---------------------------------
    def calculate(self, command, expression, show_steps=False):

        try:
            expression = expression.replace("^", "**")
            expr = sp.sympify(expression)

        except Exception as e:
            return f"Invalid mathematical expression: {e}"

        # ==============================
        # DIFFERENTIATION
        # ==============================
        if command == "diff":

            if show_steps:

                derivative = sp.diff(expr, self.x)
                steps_text = "Step 1: Identify the rule\n"

                # Power rule case
                if expr.is_Pow:
                    base = expr.base
                    exponent = expr.exp

                    steps_text += f"Expression is a power: ({base})^{exponent}\n"
                    steps_text += "Apply power rule:\n"
                    steps_text += f"d/dx(u^{exponent}) = {exponent}u^{exponent-1} * du/dx\n\n"

                    inner_derivative = sp.diff(base, self.x)

                    steps_text += "Step 2: Differentiate the inner function\n"
                    steps_text += f"u = {base}\n"
                    steps_text += f"du/dx = {inner_derivative}\n\n"

                    steps_text += "Step 3: Multiply everything\n"
                    steps_text += f"{exponent}({base})^{exponent-1} * {inner_derivative}\n\n"

                else:
                    steps_text += "Apply basic differentiation rules term by term\n\n"

                steps_text += "Final Answer:\n"
                steps_text += str(derivative)

                return self.format_output(steps_text)

            else:
                result = sp.diff(expr, self.x)

        # ==============================
        # INTEGRATION
        # ==============================
        elif command == "int":

            if show_steps:
                step_structure = integral_steps(expr, self.x)
                result = manualintegrate(expr, self.x)

                explanation = f"Integration Steps:\n{step_structure}"
                explanation += f"\n\nFinal Answer:\n{result} + C"

                return self.format_output(explanation)

            else:
                result = sp.integrate(expr, self.x)
                result = f"{result} + C"

        # ==============================
        # OTHER COMMANDS
        # ==============================
        elif command == "solve":
            result = sp.solve(expr, self.x)

        elif command == "expand":
            result = sp.expand(expr)

        elif command == "factor":
            result = sp.factor(expr)

        elif command == "simplify":
            result = sp.simplify(expr)

        else:
            return "Unknown math command."

        return self.format_output(result)

    # ---------------------------------
    # Clean output formatting
    # ---------------------------------
    def format_output(self, result):
        formatted = str(result)
        formatted = formatted.replace("**", "^")
        formatted = formatted.replace("*", "")
        return formatted