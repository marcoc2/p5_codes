from manim import *

class TextOnImage(Scene):
    def construct(self):
        # 1. Carregar a imagem de fundo
        # Substitua "sua_imagem.jpg" pelo caminho real da imagem
        # A imagem será dimensionada para ocupar a tela toda
        bg_image = ImageMobject("sua_imagem.jpg")
        bg_image.scale_to_fit_height(config.frame_height)
        
        # 2. Criar o texto que vai por cima
        # Usamos um fundo escuro (background_stroke_width) para dar contraste
        # caso a imagem seja clara
        text = Text(
            "Texto sobre a Imagem!", 
            font_size=72,
            color=YELLOW
        ).add_background_rectangle(color=BLACK, opacity=0.6, buff=0.2)
        
        # 3. Adicionar a imagem e animar o texto
        self.add(bg_image)
        self.play(Write(text))
        self.wait(2)
