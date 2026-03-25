import flet as ft

def main(page: ft.Page):

    def changeColor(e):
       red = int(redSlider.value)
       green = int(greenSlider.value)
       blue = int(blueSlider.value)

       page.bgcolor = f"#{red:02x}{green:02x}{blue:02x}"
       colorText.value = f"RGB: ({red}, {green}, {blue})"

    redSlider = ft.Slider(label="Red", value=0, min=0, max=255, divisions=255, on_change=changeColor)
    greenSlider = ft.Slider(label="Green", value=0, min=0, max=255, divisions=255, on_change=changeColor)
    blueSlider = ft.Slider(label="Blue", value=0, min=0, max=255, divisions=255, on_change=changeColor)

    colorText = ft.Text(value="RGB: (0, 0, 0)")
    page.add(colorText, redSlider, greenSlider, blueSlider)

ft.run(main=main)



