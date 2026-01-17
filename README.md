# Random Quote Generator 💭

A beautiful, minimal Random Quote Generator built with Python and Streamlit for CodeAlpha Internship Task 2.

## 🎯 Features

- **Random Quote Display**: Get a new inspirational quote with every click
- **Clean UI**: Modern, light-themed interface with smooth animations
- **Responsive Design**: Centered quote card with elegant styling
- **20+ Quotes**: Curated collection of inspirational quotes from famous personalities
- **Smooth Updates**: No flickering, seamless quote transitions

## 🛠 Technologies Used

- **Python 3.7+**
- **Streamlit**: Web framework for creating the app
- **Custom CSS**: For beautiful light theme styling

## 📋 Prerequisites

Make sure you have Python installed on your system. You can download it from [python.org](https://www.python.org/downloads/).

## 🚀 Installation & Setup

### 1. Clone or Download the Project

Save the `app.py` file to your desired directory.

### 2. Install Streamlit

Open your terminal (VS Code Terminal or Command Prompt) and run:

```bash
pip install streamlit
```

### 3. Run the Application

Navigate to the directory containing `app.py` and run:

```bash
streamlit run app.py
```

The app will automatically open in your default web browser at `http://localhost:8501`

## 💡 How to Use

1. **Launch the app** using the command above
2. **View a random quote** displayed on page load
3. **Click "New Quote"** button to get a new random inspirational quote
4. **Enjoy the smooth animations** and clean design!

## 📁 Project Structure

```
random-quote-generator/
│
├── app.py              # Main Streamlit application
└── README.md           # Project documentation
```

## 🎨 Design Features

- **Light Theme**: Custom CSS forcing a bright, professional appearance
- **Gradient Background**: Subtle gradient on quote card
- **Hover Effects**: Interactive animations on quote card and button
- **Rounded Corners**: Modern, soft design elements
- **Box Shadows**: Depth and elevation for better visual hierarchy
- **Typography**: Mix of serif (Georgia) for quotes and sans-serif (Arial) for other text
- **Color Scheme**: 
  - Background: `#f5f7fa` (Light gray-blue)
  - Card: White gradient
  - Text: `#2c3e50` (Dark gray)
  - Button: Blue gradient (`#3498db`)

## 📝 Code Highlights

### Key Features Implemented:

1. **Session State Management**: Ensures quotes persist properly
2. **Random Selection**: Uses `random.choice()` for quote selection
3. **Duplicate Prevention**: Ensures you don't get the same quote twice in a row
4. **Custom Styling**: Extensive CSS for professional appearance
5. **Smooth Reloading**: Uses `st.rerun()` for flicker-free updates

### Quote Data Structure:

```python
quotes = [
    {
        "quote": "Quote text here",
        "author": "Author name"
    },
    # ... more quotes
]
```

## 🔧 Customization

### Adding More Quotes

Edit the `quotes` list in `app.py`:

```python
quotes = [
    {
        "quote": "Your new quote here",
        "author": "Author Name"
    },
    # Add more quotes...
]
```

### Changing Colors

Modify the CSS in the `st.markdown()` section:

- **Background**: Change `.stApp { background-color: #f5f7fa; }`
- **Button Color**: Modify `div.stButton > button` gradient colors
- **Text Color**: Update `.quote-text { color: #2c3e50; }`

## 🐛 Troubleshooting

### App won't start?
- Make sure Streamlit is installed: `pip install streamlit`
- Check Python version: `python --version` (3.7+ required)

### Port already in use?
Run on a different port:
```bash
streamlit run app.py --server.port 8502
```

### Quotes not changing?
- Make sure you're clicking the "New Quote" button
- Check browser console for any errors

## 📸 Screenshots

The app features:
- Centered quote card with gradient background
- Large, readable quote text with decorative quotation mark
- Author attribution below the quote
- Blue gradient button for getting new quotes
- Smooth hover animations

## 🎓 Learning Outcomes

This project demonstrates:
- Building web apps with Streamlit
- Custom CSS styling in Streamlit
- State management with `st.session_state`
- Random data selection in Python
- Creating responsive, user-friendly interfaces

## 👨‍💻 Author

Created for **CodeAlpha Internship - Task 2**

## 📄 License

This project is open source and available for educational purposes.

## 🙏 Acknowledgments

- Quotes from various inspirational figures
- Built with [Streamlit](https://streamlit.io/)
- Part of CodeAlpha Internship Program

---

**Happy Coding! 🚀**