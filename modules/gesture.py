class GestureState:

    def __init__(self):
        self.dragging = False
        self.scrolling = False

    def drag(self, pinching):

        # Pinch started
        if pinching and not self.dragging:
            self.dragging = True
            return "START_DRAG"

        # Pinch continues
        if pinching and self.dragging:
            return "DRAGGING"

        # Pinch released
        if not pinching and self.dragging:
            self.dragging = False
            return "END_DRAG"

        return "NONE"

    def scroll(self, scrolling):
        if scrolling and not self.scrolling:
            self.scrolling = True
            return "START_SCROLL"
        if scrolling and self.scrolling:
            return "SCROLLING"
        if not scrolling and self.scrolling:
            self.scrolling = False
            return "END_SCROLL"
        return "NONE"
