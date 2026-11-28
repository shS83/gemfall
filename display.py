"""Resolution-independent presentation for the original logical game canvas."""
import pygame as pg


def fit_size(content, bounds):
    """Fit content inside bounds without stretching; dimensions are positive."""
    cw, ch = content
    bw, bh = bounds
    scale = min(max(1, bw) / cw, max(1, bh) / ch)
    return max(1, round(cw * scale)), max(1, round(ch * scale))


class GameDisplay:
    def __init__(self, logical_size):
        self.logical_size = logical_size
        desktop = pg.display.get_desktop_sizes()[0]
        self.window_size = fit_size(logical_size, tuple(int(n * .9) for n in desktop))
        self.fullscreen = False
        self.window = pg.display.set_mode(self.window_size, pg.RESIZABLE)
        self.canvas = pg.Surface(logical_size, 0, 32, (0x00ff0000, 0x0000ff00, 0x000000ff, 0))
        self._scaled = None

    def toggle_fullscreen(self):
        if not self.fullscreen:
            self.window_size = pg.display.get_window_size()
            self.window = pg.display.set_mode((0, 0), pg.FULLSCREEN)
            self.fullscreen = True
        else:
            self.window = pg.display.set_mode(self.window_size, pg.RESIZABLE)
            self.fullscreen = False
        self._scaled = None

    def handle_event(self, event):
        if event.type == pg.KEYDOWN and event.key == pg.K_F11:
            self.toggle_fullscreen()
            return True
        if event.type == pg.VIDEORESIZE:
            # Pygame 2 resizes the display surface automatically.
            self.window = pg.display.get_surface()
            if not self.fullscreen:
                self.window_size = pg.display.get_window_size()
            return True
        return False

    def present(self):
        self.window = pg.display.get_surface()
        w, h = self.window.get_size()
        size = fit_size(self.logical_size, (w, h))
        if size == self.logical_size:
            frame = self.canvas
        else:
            if self._scaled is None or self._scaled.get_size() != size:
                self._scaled = pg.Surface(size, 0, 32, self.canvas.get_masks())
            pg.transform.smoothscale(self.canvas, size, self._scaled)
            frame = self._scaled
        if size != (w, h):
            self.window.fill((0, 0, 0))
        self.window.blit(frame, ((w - size[0]) // 2, (h - size[1]) // 2))
        pg.display.flip()
