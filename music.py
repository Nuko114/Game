import os

# Hide pygame's welcome message so it doesn't show up in the game.
os.environ["PYGAME_HIDE_SUPPORT_PROMPT"] = "1"

import pygame

SOUND_FOLDER = os.path.join(os.path.dirname(os.path.abspath(__file__)), "sounds")
MENU_SONG = "main_menu.ogg"

current_song = None


def play_song(filename: str):
    """Loop a song forever. Does nothing if it is already playing."""
    global current_song

    if filename == current_song:
        return

    try:
        pygame.mixer.init()
        pygame.mixer.music.load(os.path.join(SOUND_FOLDER, filename))
        pygame.mixer.music.play(-1)  # -1 means loop forever
        current_song = filename
    except (pygame.error, FileNotFoundError) as error:
        # The game keeps running even if the sound can't play.
        print(f"(Could not play {filename}: {error})")


def play_menu():
    play_song(MENU_SONG)


def stop():
    """Stop whatever song is playing."""
    global current_song

    if current_song is not None:
        pygame.mixer.music.stop()
        current_song = None
