import tkinter as tk
from tkinter import messagebox

class GomokuApp:
    def __init__(self, root):
        self.root = root
        self.root.title("AI Gomoku")
        self.selected_algorithm = tk.StringVar(value="Minimax")
        self.create_widgets()

    def create_widgets(self):
        # Create the main frame
        main_frame = tk.Frame(self.root)
        main_frame.pack(padx=300, pady=300)

        # Create the algorithm selection label and option menu
        tk.Label(main_frame, text="选择AI算法:").grid(row=0, column=0, pady=5)
        algorithms = ["Minimax", "Alpha-Beta剪枝", "Negamax"]
        algorithm_menu = tk.OptionMenu(main_frame, self.selected_algorithm, *algorithms)
        algorithm_menu.grid(row=0, column=1, pady=5)

        # Create the start game button
        start_button = tk.Button(main_frame, text="开始游戏", command=self.start_game)
        start_button.grid(row=1, column=0, columnspan=2, pady=10)

    def start_game(self):
        selected_algorithm = self.selected_algorithm.get()
        messagebox.showinfo("游戏开始", f"您选择的AI算法是: {selected_algorithm}")
        # Here you would start the game with the selected algorithm
        # For example, you could call a function to initialize the game board and start the AI
        # self.initialize_game(selected_algorithm)
        # self.play_game()

def main():
    root = tk.Tk()
    app = GomokuApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()
