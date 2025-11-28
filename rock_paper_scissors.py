"""
Create a Rock Paper Scissors game where the player inputs their choice
and plays  against a computer that randomly selects its move, 
with the game showing who won each round.
Add a score counter that tracks player and computer wins, 
and allow the game to continue until the player types “quit”.
"""

import random
import tkinter as tk
from tkinter import messagebox

def get_computer_choice():
    return random.choice(['rock', 'paper', 'scissors']) 
def determine_winner(player, computer):
    if player == computer:
        return 'tie'
    elif (player == 'rock' and computer == 'scissors') or \
         (player == 'paper' and computer == 'rock') or \
         (player == 'scissors' and computer == 'paper'):            
        return 'player'
    else:
        return 'computer'       
class RockPaperScissorsGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Rock Paper Scissors")
        self.root.geometry("400x300")
        
        self.player_score = 0
        self.computer_score = 0
        self.ties = 0  # Track number of ties
        
        # Title
        title_label = tk.Label(root, text="Rock Paper Scissors", font=("Arial", 20, "bold"))
        title_label.pack(pady=10)
        
        # Score display
        self.score_label = tk.Label(
            root, 
            text=f"You: {self.player_score}  Computer: {self.computer_score}  Ties: {self.ties}", 
            font=("Arial", 14)
        )
        self.score_label.pack(pady=10)
        
        # Result display
        self.result_label = tk.Label(root, text="Make your choice!", font=("Arial", 12))
        self.result_label.pack(pady=10)
        
        # Button frame
        button_frame = tk.Frame(root)
        button_frame.pack(pady=20)
        
        rock_btn = tk.Button(button_frame, text="Rock", width=10, command=lambda: self.play('rock'))
        rock_btn.grid(row=0, column=0, padx=5)
        
        paper_btn = tk.Button(button_frame, text="Paper", width=10, command=lambda: self.play('paper'))
        paper_btn.grid(row=0, column=1, padx=5)
        
        scissors_btn = tk.Button(button_frame, text="Scissors", width=10, command=lambda: self.play('scissors'))
        scissors_btn.grid(row=0, column=2, padx=5)
        
        # Quit button
        quit_btn = tk.Button(root, text="Quit", width=15, command=self.quit_game)
        quit_btn.pack(pady=10)
    
    def play(self, player_choice):
        computer_choice = get_computer_choice()
        winner = determine_winner(player_choice, computer_choice)
        
        if winner == 'player':
            self.player_score += 1
            result_text = (
                f"Player choice: {player_choice}\n"
                f"Computer choice: {computer_choice}\n"
                "You win!"
            )
        elif winner == 'computer':
            self.computer_score += 1
            result_text = (
                f"Player choice: {player_choice}\n"
                f"Computer choice: {computer_choice}\n"
                "Computer wins!"
            )
        else:
            self.ties += 1
            result_text = (
                f"Player choice: {player_choice}\n"
                f"Computer choice: {computer_choice}\n"
                "It's a tie!"
            )
        
        self.result_label.config(text=result_text)
        self.score_label.config(
            text=f"You: {self.player_score}  Computer: {self.computer_score}  Ties: {self.ties}"
        )
    
    def quit_game(self):
        if messagebox.askyesno("Quit", "Are you sure you want to quit?"):
            self.root.destroy()

if __name__ == "__main__":
    root = tk.Tk()
    gui = RockPaperScissorsGUI(root)
    root.mainloop()

