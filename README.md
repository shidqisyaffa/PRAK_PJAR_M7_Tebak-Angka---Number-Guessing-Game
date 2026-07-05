# 🎯 Tebak Angka - Number Guessing Game

A modern web-based number guessing game built with Flask and HTML/CSS. Players try to guess a randomly generated number between 1 and 100, receiving helpful hints after each attempt.

---

## ✨ Features

- **🔢 Random Number Generation** - Generates a secret number between 1-100
- **💬 Real-time Feedback** - Tells players if their guess is too high, too low, or correct!
- **🔄 Reset Functionality** - Start over with a new random number anytime
- **📊 Game Statistics** - Displays target number and last guess for reference
- **🎨 Modern UI Design** - Beautiful gradient interface with smooth animations
- **📱 Responsive Layout** - Works perfectly on desktop, tablet, and mobile devices

---

## 🏗️ Project Structure

```
.
├── app.py              # Main Flask application
├── templates/
│   └── index.html      # Game interface with embedded CSS
└── README.md           # This file
```

### File Descriptions:

| File | Description |
|------|-------------|
| `app.py` | Flask backend - handles routes, session management, and game logic |
| `templates/index.html` | Frontend UI - complete HTML with embedded CSS styling |

---

## 🚀 How to Run

### Prerequisites
- Python 3.7 or higher
- pip (Python package manager)

### Installation & Running

1. **Install Flask** (if not already installed):
   ```bash
   pip install flask
   ```

2. **Run the application**:
   ```bash
   python app.py
   ```

3. **Open your browser** and navigate to:
   ```
   http://localhost:5000
   ```

---

## 🎮 How to Play

1. The game generates a random number between 1 and 100
2. Enter your guess in the input field (must be between 1-100)
3. Click **\"Tebak!\"** to submit your guess
4. Receive feedback:
   - 🎉 **Selamat!** - You guessed correctly! Game resets automatically
   - ⬇️ **Terlalu rendah** - The secret number is higher
   - ⬆️ **Terlalu tinggi** - The secret number is lower
5. Use **\"Mulai Ulang\"** to play again with a new number

---

## 🛠️ Technologies Used

| Category | Technology |
|----------|------------|
| **Backend Framework** | Flask (Python) |
| **Session Management** | Flask Sessions |
| **Frontend** | HTML5, CSS3 |
| **Styling** | Modern CSS with gradients and animations |
| **Responsive Design** | Mobile-first approach |

---

## 📁 Key Routes

| Route | Method | Description |
|-------|--------|-------------|
| `/` | GET | Main game page - initializes new game if needed |
| `/tebak` | POST | Processes user's guess and displays feedback |
| `/reset` | GET | Resets the game with a new random number |

---

## 🎨 UI Highlights

- **Gradient Background** - Purple-to-indigo gradient for visual appeal
- **Card-Based Layout** - Clean, modern container design
- **Interactive Elements** - Hover effects and smooth transitions
- **Color-Coded Feedback** - Green for success, red for errors, blue for info
- **Statistics Panel** - Quick reference for game state

---

## 🔧 Configuration

The application uses a simple secret key for session management:
```python
app.secret_key = 'rahasia-tebakan'
```

You can change this in `app.py` if needed.

---

## 🚀 Future Improvements

Here are some ideas to expand the game:

- [ ] Add difficulty levels (easier/harder ranges)
- [ ] Track high scores and statistics
- [ ] Add hint system with progressive clues
- [ ] Implement a timer/round limit
- [ ] Multiplayer mode over network
- [ ] Add sound effects for feedback
- [ ] Create an admin panel to view game history

---

## 📝 License

This project is open source and available for educational purposes. Feel free to modify and distribute as needed.

---

## 👨‍💻 Author

Built with ❤️ using Flask and modern web technologies.

---

**Happy Guessing! 🎮**

