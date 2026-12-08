import os

# Hide pygame's welcome message so it doesn't show up in the game.
os.environ["PYGAME_HIDE_SUPPORT_PROMPT"] = "1"

import pygame

SOUND_FOLDER = os.path.join(os.path.dirname(os.path.abspath(__file__)), "sounds")
MENU_SONG = "main_menu.ogg"
FIGHT_SONG = "fight_music.ogg"
BOSS_SONG = "bullets_for_bella_boss_theme.ogg"

# Volume goes from 0.0 (silent) to 1.0 (full).
MENU_VOLUME = 1.0
FIGHT_VOLUME = 0.5
BOSS_VOLUME = 0.5

current_song = None


def play_song(filename: str, volume: float):
    """Loop a song forever. Does nothing if it is already playing."""
    global current_song

    if filename == current_song:
        return

    try:
        pygame.mixer.init()
        pygame.mixer.music.load(os.path.join(SOUND_FOLDER, filename))
        pygame.mixer.music.set_volume(volume)
        pygame.mixer.music.play(-1)  # -1 means loop forever
        current_song = filename
    except (pygame.error, FileNotFoundError) as error:
        # The game keeps running even if the sound can't play.
        print(f"(Could not play {filename}: {error})")


def play_menu():
    play_song(MENU_SONG, MENU_VOLUME)


def play_fight():
    play_song(FIGHT_SONG, FIGHT_VOLUME)

def play_boss():
    play_song(BOSS_SONG, BOSS_VOLUME)


def stop():
    """Stop whatever song is playing."""
    global current_song

    if current_song is not None:
        pygame.mixer.music.stop()
        current_song = None
