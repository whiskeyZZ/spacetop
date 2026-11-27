from textual.app import App, ComposeResult
from textual.widget import Widget
from textual.theme import Theme
from textual.containers import Horizontal, Vertical, Center, Middle
from textual_image.widget import Image
from textual.color import Color
from PIL import Image as PILImage
from issdata import ISSData, getISSData
from rich.text import Text
from rich import cells
import os


class ISSWidget(Widget):


    def on_mount(self):
        self.styles.border = ("heavy", "white")
        self.border_title = "ISS Live"
        self.styles.width = "auto"
        self.styles.height = "auto"
        self.styles.padding = (1, 2)
        self.styles.text_align = "center"

    def render(self):
        map = getISSData().render_grid()
        t = Text()
        for c in map:
            if c == "|" or c == "-":
                t.append(c, style="#ffffff")
            else:
                t.append(c)

        return t

class PositionWidget(Widget):
 
    def on_mount(self):
        self.styles.border = ("heavy", "white")
        self.border_title = "Position"
        self.styles.width = "33"
        self.styles.height = "auto"
        self.styles.padding = (1, 2)

    def render(self):
        return f"Latitude:  {str(getISSData().lat)[:17]}\nLongitude: {str(getISSData().lon)[:17]}"

class AltitudeWidget(Widget):

    def on_mount(self):
        self.styles.border = ("heavy", "white")
        self.border_title = "Altitude"
        self.styles.width = "23"
        self.styles.height = "auto"
        self.styles.padding = (1, 2)

    def render(self):
        return f"{str(getISSData().alt)[:15]}km\n"

class VelocityWidget(Widget):

    def on_mount(self):
        self.styles.border = ("heavy", "white")
        self.border_title = "Velocity"
        self.styles.width = "25"
        self.styles.height = "auto"
        self.styles.padding = (1, 2)

    def render(self):
        return f"{getISSData().vel}km/h\n"

class VisibilityWidget(Widget):

    def on_mount(self):
        self.styles.border = ("heavy", "white")
        self.border_title = "Visibility"
        self.styles.width = "17"
        self.styles.height = "auto"
        self.styles.padding = (1, 2)

    def render(self):
        return f"{getISSData().vis}\n "

class CountryWidget(Widget):

    def on_mount(self):
        self.styles.border = ("heavy", "white")
        self.border_title = "Country"
        self.styles.width = "20"
        self.styles.height = "6"
        self.styles.padding = (1, 2)

    def render(self):
        return f"{getISSData().country} "

class RocketWidget(Widget):
    def on_mount(self):
        self.styles.border = ("heavy", "white")
        self.styles.width = "auto"
        self.styles.height = "auto"

    def render(self):
        return "⋆｡ﾟ🪐｡\n⋆｡ ﾟ☾\n ﾟ｡\n   🔭"

class StarWidget(Widget):
    def on_mount(self):
        self.styles.border = ("heavy", "white")
        self.styles.width = "25"
        self.styles.height = "auto"

    def render(self):
        return "಄ ⋆｡ﾟ🪐｡⋆｡ ﾟ☾ ﾟ｡⋆₊ 🌀⊹⭑\n˚☽˚.⋆ 🚀. ݁₊ ⊹ .🌙 ݁˖ . ݁  \n✨ 🌑  🌒  🌓  🌔  🌕 ⊹\n☾☼ . ܁₊ ⊹ . ܁🌌˖ . ܁ 💫"

class SpaceTimeWidget(Widget):
    
    def on_mount(self):
        self.styles.border = ("heavy", "white")
        self.border_title = "Time in Space"
        self.styles.width = "25"
        self.styles.height = "auto"
    
    def render(self):
        return f" {getISSData().years.rjust(3)} years\n {getISSData().months.rjust(3)} months\n {getISSData().days.rjust(3)} days"

class PatchWidget(Widget):
 
    def on_mount(self):
        self.styles.border = ("heavy", "white")
        self.border_title = "Mission"
        self.styles.width = "25"
        self.styles.height = "12"
        self.styles.padding = (1, 3)

        
    def compose(self) -> ComposeResult:
        bg = Color.parse(self.screen.styles.background.hex)
        img = getISSData().patch_image.convert("RGBA")
        base = PILImage.new("RGBA", img.size, (bg.r, bg.g, bg.b, 255))
        flattened = PILImage.alpha_composite(base, img).convert("RGB")
        img_widget = Image(flattened)
        img_widget.styles.width = 16
        img_widget.styles.height = 8
        yield img_widget

class CrewWidget(Widget):

    def on_mount(self):
        self.styles.border = ("heavy", "white")
        self.border_title = "Crew"
        self.styles.width = "25"
        self.styles.height = "1fr"
        self.styles.text_align = "center"
        self.styles.overflow_y = "auto"

    def render(self):
        return f"{getISSData().crew}"

class SpaceTopApp(App):

    BINDINGS = [("q", "quit")]

    spacetheme = Theme(
        name="spacetheme",
        primary="#485789",
        background="#050B19",
        surface="#050B19"
    )

    CSS = """
    .top-row {
        min-height: 34;
    }
    .container {
        padding-left: 3;
    }
    """
    
    async def on_mount(self):

        await getISSData().get_data()
        self.set_interval(5.0, self.update_data)
        self.register_theme(self.spacetheme)
        self.theme = "spacetheme"
        

    async def update_data(self):
        await getISSData().get_data()
        
        self.query_one(ISSWidget).refresh()
        self.query_one(PositionWidget).refresh()
        self.query_one(AltitudeWidget).refresh()
        self.query_one(VisibilityWidget).refresh()
        self.query_one(CountryWidget).refresh()

    def compose(self) -> ComposeResult:
        with Vertical(classes="container"):
            with Horizontal(classes="top-row"):
                yield ISSWidget()
                with Vertical():
                    yield PatchWidget()
                    yield SpaceTimeWidget()
                    yield CrewWidget()
            with Horizontal():
                yield PositionWidget()
                yield AltitudeWidget()
                yield VelocityWidget()
                yield VisibilityWidget()
                yield CountryWidget()
                yield RocketWidget()
                yield StarWidget()

if __name__ == "__main__":

    app = SpaceTopApp()    
    app.run()
