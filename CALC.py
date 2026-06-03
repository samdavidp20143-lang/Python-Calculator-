import tkinter as tk

class Calculator:
    def __init__(self, root):
        self.root = root
        self.root.title("Calculator")
        self.root.geometry("320x500")
        self.root.configure(bg="#1e1e1e")

        self.expression = ""

        # DISPLAY
        self.display = tk.Entry(root, font=("Segoe UI", 24), bd=0,
                                bg="#1e1e1e", fg="white",
                                justify="right")
        self.display.pack(fill="both", ipadx=8, ipady=20, padx=10, pady=10)

        # BUTTON FRAME
        frame = tk.Frame(root, bg="#1e1e1e")
        frame.pack()

        buttons = [
            ["%", "CE", "C", "⌫"],
            ["1/x", "x²", "√", "÷"],
            ["7", "8", "9", "×"],
            ["4", "5", "6", "-"],
            ["1", "2", "3", "+"],
            ["+/-", "0", ".", "="]
        ]

        for r, row in enumerate(buttons):
            for c, text in enumerate(row):
                self.create_button(frame, text, r, c)

    def create_button(self, frame, text, r, c):
        btn = tk.Button(frame, text=text, font=("Segoe UI", 14),
                        bg="#2d2d2d", fg="white",
                        width=5, height=2,
                        command=lambda t=text: self.on_click(t))
        btn.grid(row=r, column=c, padx=3, pady=3)

    def on_click(self, char):
        if char == "C":
            self.expression = ""
        elif char == "CE":
            self.expression = ""
        elif char == "⌫":
            self.expression = self.expression[:-1]
        elif char == "=":
            try:
                self.expression = str(eval(self.expression))
            except:
                self.expression = "Error"
        elif char == "+/-":
            if self.expression:
                if self.expression[0] == "-":
                    self.expression = self.expression[1:]
                else:
                    self.expression = "-" + self.expression
        elif char == "%":
            try:
                self.expression = str(float(self.expression) / 100)
            except:
                self.expression = "Error"

        # BASIC ONLY — ignore advanced buttons
        elif char in ["1/x", "x²", "√"]:
            pass

        else:
            # Replace symbols
            if char == "×":
                char = "*"
            elif char == "÷":
                char = "/"

            self.expression += char

        self.update_display()

    def update_display(self):
        self.display.delete(0, tk.END)
        self.display.insert(0, self.expression)


# RUN
root = tk.Tk()
Calculator(root)
root.mainloop()
