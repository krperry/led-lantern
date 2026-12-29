"""Draws the field, everything in it, and the numbers beside it."""
import math

import pygame

from game import (FULL_HULL, GEODE, HIGH, LIVE, MOTH, SHARD, SHIP_RADIUS,
                  SPARK, WIDE)
from panel import BLACK, RED, WHITE, YELLOW, Panel

TEAL, VIOLET, PINK = (70, 220, 210), (190, 140, 255), (255, 110, 150)
SCALE = 0.77
FIELD = pygame.Rect(215, 146, round(WIDE * SCALE), round(HIGH * SCALE))
COLORS = {GEODE: TEAL, SHARD: VIOLET, MOTH: PINK, SPARK: YELLOW}


class Field(Panel):
    CASE, TRIM = (52, 40, 22), (255, 190, 60)

    def __init__(self) -> None:
        super().__init__()
        self.empty: dict = {}            # the field with nothing in it

    def draw(self, surface, game) -> None:
        surface.blit(self.background(), FIELD)
        surface.set_clip(FIELD)
        for thing in game.things:
            for place in self.places(thing, thing.radius * 2):
                self.thing(surface, place, thing)
        for shot in game.shots:
            for place in self.places(shot, 5):
                pygame.draw.circle(surface, WHITE, place, 5)
        if game.state != LIVE or not round(game.safe * 8) % 2:
            for place in self.places(game, 40):     # else it blinks
                self.ship(surface, place, game.heading)
        surface.set_clip(None)
        pygame.draw.rect(surface, WHITE if self.contrast else self.TRIM,
                         FIELD.inflate(6, 6), 3, border_radius=6)
        self.window(surface, (128, 160), "SCORE", f"{game.score:5d}", 17)
        if not game.practice:
            self.window(surface, (128, 290), "SECTOR", f"{game.sector:2d}",
                        28)
            self.window(surface, (128, 440), "TARGETS",
                        f"{len(game.targets()):2d}", 28)
        self.bar(surface, (1048, 200, 50, 260), game.hull, FULL_HULL,
                 label="HULL")

    def background(self) -> pygame.Surface:
        key = self.contrast, self.brightness
        if key not in self.empty:
            sheet = pygame.Surface(FIELD.size)
            sheet.fill(BLACK)
            if not self.contrast:        # lights that are off
                for row in range(14):
                    for column in range(20):
                        self.light(sheet, (19 + round(column * 38.5),
                                           19 + round(row * 38.5)), "off")
            self.empty[key] = sheet
        return self.empty[key]

    @staticmethod
    def places(thing, room: float):
        """Where it is drawn. At an edge, it shows at the other one too."""
        for x in (thing.x, thing.x - WIDE, thing.x + WIDE):
            for y in (thing.y, thing.y - HIGH, thing.y + HIGH):
                if -room < x < WIDE + room and -room < y < HIGH + room:
                    yield (FIELD.x + round(x * SCALE),
                           FIELD.y + round(y * SCALE))

    def thing(self, surface, place, thing) -> None:
        """Each kind has a shape of its own, and not only a colour."""
        x, y = place
        size, color = round(thing.radius * SCALE), COLORS[thing.kind]
        if thing.kind == GEODE:
            self.light(surface, place, "ring", color, size)
            self.light(surface, place, "dot", WHITE, size // 3)
        elif thing.kind == SHARD:
            self.light(surface, place, "diamond", color, size)
        elif thing.kind == MOTH:         # two wings
            half = size // 2 + 1
            self.light(surface, (x - half, y), "right", color, half + 4)
            self.light(surface, (x + half, y), "left", color, half + 4)
        else:
            self.light(surface, place, "cross", color, size - 2)

    def ship(self, surface, place, heading: float) -> None:
        """A round lamp, with a beam that shows where it points."""
        x, y = place
        tip = (x + math.sin(heading) * 30, y - math.cos(heading) * 30)
        pygame.draw.line(surface, WHITE, place, tip, 6)
        self.light(surface, place, "dot", RED, round(SHIP_RADIUS * SCALE))


def draw_icon(big: pygame.Surface) -> None:
    pygame.draw.rect(big, Field.CASE, (0, 0, 1024, 1024), border_radius=180)
    pygame.draw.rect(big, BLACK, (100, 100, 824, 824), border_radius=80)
    pygame.draw.polygon(big, (120, 90, 30), [(330, 700), (560, 130),
                                             (890, 460)])
    pygame.draw.circle(big, YELLOW, (330, 700), 130)
    pygame.draw.circle(big, WHITE, (330, 700), 60)
    pygame.draw.circle(big, TEAL, (690, 330), 130, 46)
    pygame.draw.polygon(big, VIOLET, [(760, 620), (840, 730), (760, 840),
                                      (680, 730)])
