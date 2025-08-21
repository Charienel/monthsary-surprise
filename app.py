import streamlit as st

st.set_page_config(page_title="Happy 20th Monthsary 💖", page_icon="💝", layout="centered")

# 🎶 Background music (auto-play & loop)
st.markdown(
    """
    <audio autoplay loop>
      <source src="https://www.bensound.com/bensound-music/bensound-romantic.mp3" type="audio/mp3">
    </audio>
    """,
    unsafe_allow_html=True
)

# 🌸 Custom CSS for theme + floating hearts
st.markdown(
    """
    <style>
    body {
        background: linear-gradient(135deg, #ffdde1, #ee9ca7);
        color: #5a2a2a;
        font-family: "Comic Sans MS", cursive, sans-serif;
    }

    .stButton button {
        background-color: #ff5e7e;
        color: white;
        border-radius: 12px;
        font-size: 18px;
        padding: 10px 20px;
        border: none;
        box-shadow: 0 4px 6px rgba(0,0,0,0.2);
        cursor: pointer;
    }

    .stButton button:hover {
        background-color: #ff2e63;
        transform: scale(1.05);
    }

    @keyframes float {
        0%   { transform: translateY(100vh) scale(1); opacity: 1; }
        100% { transform: translateY(-10vh) scale(1.5); opacity: 0; }
    }

    .hearts {
        position: fixed;
        bottom: 0;
        left: 50%;
        font-size: 24px;
        animation: float 6s linear infinite;
    }
    </style>

    <div class="hearts">💖</div>
    <div class="hearts" style="left:30%; animation-duration: 7s;">💕</div>
    <div class="hearts" style="left:70%; animation-duration: 5s;">💓</div>
    <div class="hearts" style="left:40%; animation-duration: 8s;">❤️</div>
    <div class="hearts" style="left:60%; animation-duration: 6s;">💞</div>
    """,
    unsafe_allow_html=True
)

# 🌟 Step-by-step surprise logic
if "step" not in st.session_state:
    st.session_state.step = 1

st.title("💌 A Little Surprise for You 💌")

if st.session_state.step == 1:
    st.write("Hey love, I have something for you... Ready?")
    if st.button("Yes, show me 👉"):
        st.session_state.step = 2
        st.experimental_rerun()

elif st.session_state.step == 2:
    st.write("Hmm... not so fast 😏")
    if st.button("Okay fine, what is it?"):
        st.session_state.step = 3
        st.experimental_rerun()

elif st.session_state.step == 3:
    st.write("Almost there... one last click 💕")
    if st.button("Reveal the Surprise 🎁"):
        st.session_state.step = 4
        st.experimental_rerun()

elif st.session_state.step == 4:
    st.success("💖 Happy 20th Monthsary, my love! 💖")
    st.balloons()
    st.markdown(
        """
        <div style="text-align:center; font-size:20px; line-height:1.8;">
        
        ✨ **20 months ago, fate brought us together** ✨  
        I still remember how it all began — the little moments, the laughter,  
        the way my heart skipped when we first connected.  

        Since then, we’ve shared not only the happy days 🌸  
        but also challenges that tested us 🌧️.  
        And yet, through every up and down,  
        we always found our way back to each other ❤️.  

        These 20 months have taught me how strong our love is,  
        how beautiful it feels to have someone who stays,  
        who listens, who understands. 💕  

        You’ve become my safe place,  
        my favorite hello and my hardest goodbye. 🥹  

        💌 I promise you — this is only the beginning.  
        Here’s to countless more months,  
        years, and forever with you. 🥂  

        With all my heart,  
        **I love you. Always.** ❤️  

        </div>
        """,
        unsafe_allow_html=True
    )
