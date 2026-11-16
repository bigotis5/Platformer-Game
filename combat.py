#Authors: Connor O'Donnell, Hugh O'Donnell, Christian Arroyo, Kyle Eliazo
#Date: 11/15/26
#Description: Combat for the platformer game - weapons, hit detection and knockback

import pygame

# Weapon settings (length, thickness, knockback and cooldown come from platformer_data.csv)
WEAPON_SWING_FRAMES = 12         # How many frames a swing stays active
WEAPON_MIN_HITBOX_HEIGHT = 24    # Thin weapons still get a fair hitbox

# Colors for weapon
WEAPON_COLOR = (220, 220, 220)

# Sets up Weapon class, every player gets one
class Weapon:
    def __init__(self, name, length, thickness, knockback, cooldown):

        self.name = name
        self.length = length
        self.thickness = thickness
        self.knockback = knockback
        self.cooldown = cooldown
        self.color = WEAPON_COLOR

        self.reset()

    # Reset the weapon (used when a new match starts)
    def reset(self):

        self.swinging = False
        self.swing_timer = 0
        self.cooldown_timer = 0
        self.has_hit = False   # Makes sure one swing only hits once

    # Height the player holds the weapon at
    def hand_y(self, player):

        return player.y + player.height * 0.45

    # Start a swing if the weapon is ready
    def attack(self, player):

        if not self.swinging and self.cooldown_timer == 0:
            self.swinging = True
            self.swing_timer = WEAPON_SWING_FRAMES
            self.cooldown_timer = self.cooldown
            self.has_hit = False

    # Count down the swing and cooldown timers every frame
    def update(self):

        if self.swing_timer > 0:
            self.swing_timer -= 1
            if self.swing_timer == 0:
                self.swinging = False

        if self.cooldown_timer > 0:
            self.cooldown_timer -= 1

    # Area in front of the player that the weapon can hit
    def hitbox(self, player):

        height = max(self.thickness, WEAPON_MIN_HITBOX_HEIGHT)

        if player.facing == 1:
            left = player.x + player.width
        else:
            left = player.x - self.length

        return pygame.Rect(int(left), int(self.hand_y(player) - height / 2), self.length, height)

    # Draw the weapon (held while idle, extended while swinging)
    def draw(self, screen, player):

        # Where the player holds the weapon
        hand_x = player.x + player.width / 2 + player.facing * (player.width / 2)
        hand_y = self.hand_y(player)

        if self.swinging:
            # Extended weapon
            if player.facing == 1:
                left = player.x + player.width
            else:
                left = player.x - self.length
            visible = pygame.Rect(int(left), int(hand_y - self.thickness / 2), self.length, self.thickness)
            pygame.draw.rect(screen, self.color, visible)
        elif self.name == "fist":
            # Idle fist
            pygame.draw.circle(screen, self.color, (int(hand_x), int(hand_y)), 8)
        else:
            # Idle weapon held up at an angle
            tip = (hand_x + player.facing * 20, hand_y - 35)
            line_width = max(4, min(self.thickness // 2, 10))
            pygame.draw.line(screen, (139, 90, 43), (hand_x, hand_y), tip, line_width)


# Knock the defender away in the given direction with the weapon's knockback
def apply_knockback(defender, direction, strength):

    defender.vel_x = direction * strength


# Check if the attacker's weapon hit the defender
def handle_combat(attacker, defender):

    weapon = attacker.weapon

    if weapon.swinging and not weapon.has_hit:
        if weapon.hitbox(attacker).colliderect(defender.rect):
            weapon.has_hit = True
            apply_knockback(defender, attacker.facing, weapon.knockback)
