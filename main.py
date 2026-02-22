import streamlit as st
import pygame
import random

# Streamlit Page Setup
st.set_page_config(page_title="NASA Mario Global", layout="centered")
st.title("🚀 NASA Physics Research: Mario Sandbox")

# Pygame Setup (Virtual Surface)
WIDTH, HEIGHT = 600, 400
screen = pygame.Surface((WIDTH, HEIGHT))
pygame.init()

# --- Physics Constants ---
GRAVITY = 0.8

if 'player_y' not in st.session_state:
    st.session_state.player_y = 300
    st.session_state.vel_y = 0

# Game Logic
def update_physics():
    st.session_state.vel_y += GRAVITY
    st.session_state.player_y += st.session_state.vel_y
    if st.session_state.player_y > 350:
        st.session_state.player_y = 350
        st.session_state.vel_y = 0

update_physics()

# Drawing the Game
screen.fill((5, 5, 25)) # Deep Space Blue
pygame.draw.rect(screen, (255, 50, 50), (100, st.session_state.player_y, 30, 50)) # Player
pygame.draw.rect(screen, (0, 255, 100), (0, 380, 600, 20)) # Ground

# Display in Streamlit
st.image(pygame.surfarray.array3d(screen).swapaxes(0,1), use_column_width=True)

if st.button("JUMP (Force Vector Up)"):
    st.session_state.vel_y = -15
    st.rerun()

st.write(f"Current Velocity: {st.session_state.vel_y:.2f} m/s")
