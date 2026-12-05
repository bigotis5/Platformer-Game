#Authors: Connor O'Donnell, Hugh O'Donnell, Christian Arroyo, Kyle Eliazo
# Date: 11/15/26
#Description: Player class for movement, jumping, gravity, dropping through platforms, and attacking

import csv
import pygame
import os
from combat import Weapon

# Physics settings
GRAVITY = 0.6
JUMP_SPEED = -13
MAX_JUMPS = 2        # One jump plus one double jump
FRICTION = 0.88      # Slows knockback down over time
BASE_SPEED = 5       # Multiplied by each character's speed from the CSV

# Used until a character is picked
DEFAULT_CHARACTER = {
    "id": 0,
    "character": "default",
    "width": 40,
    "height": 100,
    "speed": 1.0,
    "weapon_name": "sword",
    "weapon_length": 80,
    "weapon_thickness": 8,
    "knockback": 12.0,
    "cooldown": 30
}


# Read every character from the CSV file into a list of dictionaries
def load_characters(path):

    characters = []    # List to hold characters

    with open(path, newline="") as file:
        for row in csv.DictReader(file):
            characters.append({
                "id": int(row["id"]),
                "character": row["character"],
                "width": int(row["character_width"]),
                "height": int(row["character_height"]),
                "speed": float(row["speed"]),
                "weapon_name": row["weapon_name"],
                "weapon_length": int(row["weapon_length"]),
                "weapon_thickness": int(row["weapon_thickness"]),
                "knockback": float(row["knockback"]),
                "cooldown": int(row["cooldown"]),
                "facing": row["facing"]
            })

    return characters


# Define Player class, set up characteristics for both players
class Player:
    def __init__(self, x, ground_y, color, controls, name="Player"):

        self.start_x = x
        self.ground_y = ground_y     # Y position of the platform the player starts on
        self.color = color
        self.controls = controls
        self.name = name

        self.set_character(DEFAULT_CHARACTER)

    # Give the player a character's size, speed, image and weapon, then reset them
    def set_character(self, character):

        self.character = character
        self.width = character["width"]
        self.height = character["height"]
        self.speed = BASE_SPEED * character["speed"]

        # Load the character's image
        if character["character"] != "default":

            image_path = os.path.join(
                os.path.dirname(os.path.abspath(__file__)),
                "images",
                character["character"] + ".png"
            )

            self.image = pygame.image.load(image_path).convert_alpha()

            # Resize image to character's height and width
            self.image = pygame.transform.scale(
                self.image, (self.width, self.height)
        )
            # Allow images to flip direction based on direction they are going
            if character["facing"] == "left":
                self.image = pygame.transform.flip(self.image, True, False)

            # Opposite facing image creation
            self.image_left = pygame.transform.flip(self.image, True, False)
        # Create the character's weapon
        self.weapon = Weapon(
            character["weapon_name"],
            character["weapon_length"],
            character["weapon_thickness"],
            character["knockback"],
            character["cooldown"]
        )

        self.reset()

    # Put the player back at the start (used for new matches)
    def reset(self):

        self.x = self.start_x
        self.y = self.ground_y - self.height   # Feet start on the platform
        self.vel_x = 0           # Knockback speed
        self.vel_y = 0
        if self.name =="Player 1":
            self.facing = 1 # 1 = right, -1 = left
        else:
            self.facing = -1
        self.on_ground = False
        self.jumps_used = 0
        self.jump_held = False
        self.drop_timer = 0
        self.weapon.reset()

    # Rectangle used for collisions
    @property
    def rect(self):
        return pygame.Rect(int(self.x), int(self.y), self.width, self.height)

    # Define movement, jumping, gravity and attacking
    def move(self, platforms):

        keys = pygame.key.get_pressed()

        # Move left and right
        if keys[self.controls["right"]]:
            self.x += self.speed
            self.facing = 1
        if keys[self.controls["left"]]:
            self.x -= self.speed
            self.facing = -1

        # Walking off a ledge uses up the first jump
        if not self.on_ground and self.jumps_used == 0:
            self.jumps_used = 1

        # Jump (only once per key press)
        jump_pressed = keys[self.controls["jump"]]
        if jump_pressed and not self.jump_held and self.jumps_used < MAX_JUMPS:
            self.vel_y = JUMP_SPEED
            self.jumps_used += 1
        self.jump_held = jump_pressed

        # Attack with the weapon
        if keys[self.controls["attack"]]:
            self.weapon.attack(self)
        self.weapon.update()

        # Apply knockback and slow it down
        self.x += self.vel_x
        self.vel_x *= FRICTION
        if abs(self.vel_x) < 0.1:
            self.vel_x = 0

        # Count down drop-through grace frames
        if self.drop_timer > 0:
            self.drop_timer -= 1

        # Drop through smaller (one-way) platforms when pressing down
        down_key = self.controls.get("down")
        if down_key and keys[down_key] and self.on_ground and self.drop_timer == 0:
            feet_y = self.y + self.height
            for platform in platforms:
                overlaps_x = self.rect.right > platform.rect.left and self.rect.left < platform.rect.right
                standing_on_top = abs(feet_y - platform.rect.top) <= 2
                if platform.one_way and overlaps_x and standing_on_top:
                    self.drop_timer = 10
                    self.on_ground = False
                    self.y += 2
                    self.vel_y = max(self.vel_y, 1)
                    break

        # Apply gravity
        previous_bottom = self.y + self.height
        self.vel_y += GRAVITY
        self.y += self.vel_y

        # Land on top of platforms (can jump up through them from below)
        self.on_ground = False
        if self.vel_y >= 0:
            new_bottom = self.y + self.height
            for platform in platforms:
                if platform.one_way and self.drop_timer > 0:
                    continue
                overlaps_x = self.rect.right > platform.rect.left and self.rect.left < platform.rect.right
                crossed_top = previous_bottom <= platform.rect.top <= new_bottom
                if overlaps_x and crossed_top:
                    self.y = platform.rect.top - self.height
                    self.vel_y = 0
                    self.on_ground = True
                    self.jumps_used = 0

    # True once the player has fallen off the screen
    def is_out(self, screen_width, screen_height):

        rect = self.rect
        return rect.top > screen_height or rect.right < 0 or rect.left > screen_width

    # Initially draw, and continually redraw players when players move
    def draw(self, screen):

        # Draw the character's image
        if hasattr(self, "image"):
            # Face right direction based on weapon
            # Face right
            if self.facing == 1:
                screen.blit(self.image, (self.x, self.y))
            # Face left
            else:
                screen.blit(self.image_left, (self.x, self.y))
        else:
            pygame.draw.rect(screen, self.color, self.rect)

        # Draw weapon
        self.weapon.draw(screen, self)
