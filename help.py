import pygame


class Help:
    """Class for display of help window"""

    def __init__(self, li_game):
        """Initialization of help window attributes."""
        self.screen = li_game.screen
        self.button_color = (0, 0, 0)
        self.text_color = (255, 255, 255)
        self.font = pygame.font.SysFont(None, 58)
        self.images = []
        self.image_rects = []

        self._prep_msg()

    def _prep_msg(self):
        """A message and a call to a method that creates images."""
        self.msg = """
Welcome in the game 'Lerka Invasion II'!

Earth is on the brink of destruction!
The sinister Lerkas are attacking!
You and your ship are the last hope for
the planet! Stop them!

To start the game select the difficulty level
and press 'Start' or press 'G' button.

Default level is 'Medium'.

Keyboard:
[CURSORS] - moving the ship
[SPACE] - front missile
[CTRL] - side missiles
[G] - start game
[Q] - quit game
"""

        self._make_images(self.msg.splitlines())

    def _make_images(self, message):
        """Making of images from message - one line for one image."""
        for oneline in message:
            self.msg_image = self.font.render(oneline, True, self.text_color, self.button_color)
            self.images.append(self.msg_image)
        self._make_rects(self.images)

    def _make_rects(self, images):
        """Making rects from images - max width rect is overall width."""
        rect_width = self._get_max_rect_width()
        top_rect = 50
        for msg_image in images:
            top_rect += 60
            msg_image_rect = msg_image.get_rect()
            msg_image_rect.update(100, top_rect, rect_width + 100,
                                       msg_image.get_height() + 100)
            self.image_rects.append(msg_image_rect)

    def show_help_window(self):
        """Displaying an empty field, followed by a message on it."""
        for image, rect in zip(self.images, self.image_rects):
            self.screen.fill(self.button_color, rect)
            self.screen.blit(image, (rect.left + 50, rect.top))

    def _get_max_rect_width(self):
        """Getting the maximal width of an image for making rect later."""
        max_width = []
        for x in self.images:
            max_width.append(x.get_width())
        return int(max(max_width))