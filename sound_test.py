import pygame

# Initialize pygame mixer
pygame.mixer.init()

# Load alarm sound
pygame.mixer.music.load("fire_alarm.mp3")

# Play sound
pygame.mixer.music.play()

input("Press Enter to stop alarm...")
pygame.mixer.music.stop()

