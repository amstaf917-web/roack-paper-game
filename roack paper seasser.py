import streamlit as st
import random

# 1. Setup
c_choices = ["rock", "paper", "scissors"]
st.set_page_config(page_title="Rock Paper Scissors", page_icon="🎮")

st.title("🪨 📄 ✂️ Rock Paper Scissors")

# 2. Sidebar Settings
st.sidebar.header("Player Settings")
player1 = st.sidebar.text_input("Enter Your Name:", "Player 1")
player2 = "Computer"

st.sidebar.write("---")
st.sidebar.markdown("### Developed by:")
st.sidebar.write("🚀 **Abdullah Maqsood**") 

# 3. Game UI
st.subheader(f"Game: {player1} vs {player2}")

# We only need one input for the Human player
p1_choice = st.selectbox(f"Hey {player1}, make your move:", c_choices)

if st.button("Play Game"):
    # Generate the computer choice ONLY when the button is clicked
    computer_choice = random.choice(c_choices)
    
    st.write("---")
    
    # Display results in columns for a better look
    res_col1, res_col2 = st.columns(2)
    res_col1.info(f"**{player1}** chose: {p1_choice}")
    res_col2.info(f"**{player2}** chose: {computer_choice}")

    # 4. Game Logic
    if p1_choice == computer_choice:
        st.warning("It's a Draw! 🤝")
    elif (
        (p1_choice == "rock" and computer_choice == "scissors") or
        (p1_choice == "scissors" and computer_choice == "paper") or
        (p1_choice == "paper" and computer_choice == "rock")
    ):
        st.success(f"🏆 {player1} Wins!")
        st.balloons()
    else:
        st.error(f"💀 {player2} Wins! Better luck next time.")

st.write("---")

# 5. Footer
st.markdown(
    """
    <style>
    .footer {
        position: fixed;
        left: 0;
        bottom: 0;
        width: 100%;
        text-align: center;
        padding: 10px;
        color: grey;
        font-size: 12px;
    }
    </style>
    <div class="footer">
        Developed with ❤️ by Abdullah Maqsood | © 2026
    </div>
    """,
    unsafe_allow_html=True
)

st.caption("Apni choice select karein aur 'Play Game' button dabayein.")