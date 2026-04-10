import flet as ft
import random

def main(page: ft.Page):

    def changeVisibility(e):
        ancho.visible = anchoasuich.value
        PIÑA.visible=piñasuich.value
        shampooh.visible=shampusuich.value
    #controls
    pizzaaaaa=ft.Image(src='images/pizzzo.jpg' ,width=300, height=300)
    ancho = ft.Image(src='images/cropped_circle_image.png' ,width=300, height=300,visible=False)
    PIÑA = ft.Image(src='images/cropped_circle_image (1).png' ,width=300, height=300,visible=False)
    shampooh= ft.Image(src='images/cropped_circle_image (2).png' ,width=300, height=300,visible=False)
    areaStack = ft.Stack(height=300, width=300,controls=[pizzaaaaa,ancho,PIÑA, shampooh])
    anchoasuich=ft.Switch(value = False, label='anchoa',on_change=changeVisibility)
    piñasuich=ft.Switch(value = False, label='piña',on_change= changeVisibility)
    shampusuich=ft.Switch(value = False, label='shampo head and shoulder anti comezon gel transpirante',on_change=changeVisibility)
    page.add(areaStack,anchoasuich,piñasuich,shampusuich)

ft.run(main=main, assets_dir="assets")