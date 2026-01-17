import streamlit as st
import random

# Page configuration
st.set_page_config(
    page_title="Random Quote Generator",
    page_icon="💭",
    layout="centered"
)

# Custom CSS for light theme and styling
st.markdown("""
    <style>
    /* Force light theme */
    .stApp {
        background-color: #f5f7fa;
    }
    
    /* Hide default Streamlit elements */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    
    /* Quote card styling */
    .quote-card {
        background: linear-gradient(135deg, #ffffff 0%, #f8f9fa 100%);
        padding: 3rem 2.5rem;
        border-radius: 20px;
        box-shadow: 0 10px 30px rgba(0, 0, 0, 0.1);
        margin: 2rem auto;
        max-width: 700px;
        text-align: center;
        transition: transform 0.3s ease;
    }
    
    .quote-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 15px 40px rgba(0, 0, 0, 0.15);
    }
    
    /* Quote text styling */
    .quote-text {
        font-family: 'Georgia', serif;
        font-size: 1.5rem;
        line-height: 1.8;
        color: #2c3e50;
        font-style: italic;
        margin-bottom: 1.5rem;
        position: relative;
    }
    
    .quote-text:before {
        content: '"';
        font-size: 4rem;
        color: #3498db;
        position: absolute;
        left: -30px;
        top: -20px;
        opacity: 0.3;
    }
    
    /* Author styling */
    .quote-author {
        font-family: 'Arial', sans-serif;
        font-size: 1.1rem;
        color: #7f8c8d;
        font-weight: 600;
        margin-top: 1rem;
    }
    
    /* Title styling */
    .app-title {
        font-family: 'Arial', sans-serif;
        font-size: 2.5rem;
        color: #2c3e50;
        text-align: center;
        margin-bottom: 0.5rem;
        font-weight: 700;
    }
    
    .app-subtitle {
        font-family: 'Arial', sans-serif;
        font-size: 1rem;
        color: #95a5a6;
        text-align: center;
        margin-bottom: 2rem;
    }
    
    /* Button styling */
    div.stButton > button {
        background: linear-gradient(135deg, #3498db 0%, #2980b9 100%);
        color: white;
        border: none;
        padding: 0.75rem 2.5rem;
        font-size: 1rem;
        font-weight: 600;
        border-radius: 50px;
        cursor: pointer;
        transition: all 0.3s ease;
        box-shadow: 0 4px 15px rgba(52, 152, 219, 0.3);
        margin: 1rem auto;
        display: block;
    }
    
    div.stButton > button:hover {
        background: linear-gradient(135deg, #2980b9 0%, #21618c 100%);
        box-shadow: 0 6px 20px rgba(52, 152, 219, 0.4);
        transform: translateY(-2px);
    }
    
    div.stButton > button:active {
        transform: translateY(0);
    }
    </style>
""", unsafe_allow_html=True)

# Collection of inspirational quotes
quotes = [
    {
        "quote": "The only way to do great work is to love what you do.",
        "author": "Steve Jobs"
    },
    {
        "quote": "Innovation distinguishes between a leader and a follower.",
        "author": "Steve Jobs"
    },
    {
        "quote": "Life is what happens when you're busy making other plans.",
        "author": "John Lennon"
    },
    {
        "quote": "The future belongs to those who believe in the beauty of their dreams.",
        "author": "Eleanor Roosevelt"
    },
    {
        "quote": "It is during our darkest moments that we must focus to see the light.",
        "author": "Aristotle"
    },
    {
        "quote": "The only impossible journey is the one you never begin.",
        "author": "Tony Robbins"
    },
    {
        "quote": "Success is not final, failure is not fatal: it is the courage to continue that counts.",
        "author": "Winston Churchill"
    },
    {
        "quote": "Believe you can and you're halfway there.",
        "author": "Theodore Roosevelt"
    },
    {
        "quote": "The way to get started is to quit talking and begin doing.",
        "author": "Walt Disney"
    },
    {
        "quote": "Don't watch the clock; do what it does. Keep going.",
        "author": "Sam Levenson"
    },
    {
        "quote": "The future depends on what you do today.",
        "author": "Mahatma Gandhi"
    },
    {
        "quote": "Everything you've ever wanted is on the other side of fear.",
        "author": "George Addair"
    },
    {
        "quote": "It always seems impossible until it's done.",
        "author": "Nelson Mandela"
    },
    {
        "quote": "Don't be pushed around by the fears in your mind. Be led by the dreams in your heart.",
        "author": "Roy T. Bennett"
    },
    {
        "quote": "The only limit to our realization of tomorrow will be our doubts of today.",
        "author": "Franklin D. Roosevelt"
    },
    {
        "quote": "Do what you can, with what you have, where you are.",
        "author": "Theodore Roosevelt"
    },
    {
        "quote": "You miss 100% of the shots you don't take.",
        "author": "Wayne Gretzky"
    },
    {
        "quote": "Whether you think you can or you think you can't, you're right.",
        "author": "Henry Ford"
    },
    {
        "quote": "The best time to plant a tree was 20 years ago. The second best time is now.",
        "author": "Chinese Proverb"
    },
    {
        "quote": "Your time is limited, don't waste it living someone else's life.",
        "author": "Steve Jobs"
    }
]

# Initialize session state for the current quote
if 'current_quote' not in st.session_state:
    st.session_state.current_quote = random.choice(quotes)

# Function to get a new quote
def get_new_quote():
    new_quote = random.choice(quotes)
    # Ensure we get a different quote
    while new_quote == st.session_state.current_quote and len(quotes) > 1:
        new_quote = random.choice(quotes)
    st.session_state.current_quote = new_quote

# App header
st.markdown('<h1 class="app-title">💭 Quote Generator</h1>', unsafe_allow_html=True)
st.markdown('<p class="app-subtitle">Discover inspiration with every click</p>', unsafe_allow_html=True)

# Display the current quote
current = st.session_state.current_quote
st.markdown(f"""
    <div class="quote-card">
        <div class="quote-text">{current['quote']}</div>
        <div class="quote-author">— {current['author']}</div>
    </div>
""", unsafe_allow_html=True)

# New Quote button
if st.button("🔄 New Quote"):
    get_new_quote()
    st.rerun()