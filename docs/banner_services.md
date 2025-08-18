# bot/services/banner_service.py

import os
import uuid
from html2image import Html2Image
from textwrap import wrap
import random

from config.logger_config import get_logger

TEMP_VIDEO_DIR = "./storage/images"  # Diretório temporário


class BannerService:
    def __init__(self):
        self.logger = get_logger(self.__class__.__name__)
        os.makedirs(TEMP_VIDEO_DIR, exist_ok=True)

    def create_text_banner(self, text: str, width: int, height: int) -> str:
        """Gera uma imagem de banner a partir do HTML template."""
        self.logger.info(f"Gerando banner com texto: {text} | Largura: {width} | Altura: {height}")
        hti = Html2Image(output_path=TEMP_VIDEO_DIR, custom_flags=["--no-sandbox", '--default-background-color=000000', '--hide-scrollbars'])

        numeros = [1, 3, 5]
        get_number = self.escolher_numero(numeros)

        TEMPLATE_PATH, blocos_html = self.get_template(3, text)
        # Lê o template HTML
        try:
            with open(TEMPLATE_PATH, 'r', encoding='utf-8') as f:
                html_template = f.read()
        except FileNotFoundError as e:
            # Log de erro caso o template não seja encontrado
            self.logger.error(f"Erro ao carregar o template HTML: {e}")
            return None
        except Exception as e:
            # Log de qualquer outro erro
            self.logger.error(f"Erro inesperado ao ler o template HTML: {e}")
            return None        
       

        self.logger.info(f"Blocos HTML gerados: {blocos_html}")        

        # Substitui o marcador no template com o texto e o tamanho da fonte
        font_size = int(height * 0.6)
        #html_content = html_template.replace('{{ text }}', text).replace('{{ font_size }}', str(font_size))

        html_content = (
            html_template
            .replace("{{ headline }}", blocos_html)
            .replace("{{ font_size }}", str(font_size))
        )

       

        # Gera o nome do arquivo para o banner
        filename = f"{uuid.uuid4()}_banner.png"
        try:
            # Cria a imagem do banner a partir do HTML
            hti.screenshot(html_str=html_content, save_as=filename, size=(width, height))
        except Exception as e:
            # Log de erro se falhar ao gerar a imagem
            self.logger.error(f"Erro ao criar o banner: {e}")
            return None

        return os.path.join(TEMP_VIDEO_DIR, filename)
    
    def escolher_numero(self, array):
        return random.choice(array)

    def headline_banner_template(self, text: str) -> str:
        return text

    def headline_text_destaque(self, text: str) -> str:
        # Detecta a palavra a destacar
        highlight_word = self.escolher_palavra_destaque(text)

        # Aplica o destaque diretamente no texto
        if highlight_word.lower() in text.lower():
            text_formatado = text.replace(
                highlight_word,
                f'<span class="highlight">{highlight_word}</span>'
            )
        else:
            text_formatado = text  # fallback sem destaque
        
        return text_formatado

    def headline_text_borde_radius(self, text: str) -> str:

        #Divide o texto em vários blocos (ajuste a largura conforme necessário)
        num_blocos = 3 if len(text.split()) > 5 else 2
        blocos = wrap(text, width=len(text) // num_blocos + 2)

        # Monta o HTML dos blocos
        blocos_html = "\n".join([f'<div class="headline-block">{bloco}</div>' for bloco in blocos])
        self.logger.info(f"Blocos HTML gerados: {blocos_html}")
        return blocos_html
    
    def headline_destaque(self, text: str) -> str:
        highlight_word = self.escolher_palavra_destaque(text)

        # Divide em blocos de até 5 palavras
        blocos = wrap(text, width=30)

        blocos_html = ""
        for bloco in blocos:
            if highlight_word.lower() in bloco.lower():
                bloco_formatado = bloco.replace(
                    highlight_word,
                    f'<span class="highlight">{highlight_word}</span>'
                )
                blocos_html += f'<div class="headline-block">{bloco_formatado}</div>\n'
            else:
                blocos_html += f'<div class="headline-block">{bloco}</div>\n'

        return blocos_html

    def headline_text_box_template(self, text: str) -> str:
         # === NOVO: Destaque automático ===
        highlight_word = self.escolher_palavra_destaque(text)
        self.logger.info(f"Palavra destacada automaticamente: {highlight_word}")

        # Divide o texto em blocos
        palavras = text.strip().split()
        blocos = []
        linha = []
        for palavra in palavras:
            linha.append(palavra)
            if len(linha) >= 3:
                blocos.append(" ".join(linha))
                linha = []
        if linha:
            blocos.append(" ".join(linha))

        # Renderiza os blocos com destaque
        blocos_html = ""
        for bloco in blocos:
            if highlight_word.lower() in bloco.lower():
                palavra_formatada = f'<span class="highlight">{highlight_word}</span>'
                bloco_formatado = bloco.replace(highlight_word, palavra_formatada)
                blocos_html += f'<div class="quote-line">{bloco_formatado}</div>\n'
            else:
                blocos_html += f'<div class="quote-line">{bloco}</div>\n'
        
        return blocos_html
    

    def get_template(self, number: int, text: str) -> tuple:

        match number:
            case 1:
                html_template = self.headline_banner_template(text)
                path_template = "templates/headline_banner_template.html"
                return path_template, html_template  
                # correto              
            
            case 2:
                html_template = self.headline_destaque(text)
                path_template = "templates/headline_template.html"
                return path_template, html_template   
                # correto                
            
            case 3:
                html_template = self.headline_text_borde_radius(text)
                path_template = "templates/headline_text_border_radius_template.html"
                return path_template, html_template  
                # correto

            case 4:
                html_template = self.headline_text_box_template(text)
                path_template = "templates/headline_text_box_template.html"
                return path_template, html_template  
                # correto
                
            case 5:
                html_template = self.headline_text_destaque(text)
                path_template = "templates/headline_text_destaque.html"
                return path_template, html_template  
       
    
    def escolher_palavra_destaque(self, texto: str) -> str:

        IGNORAR = {
            "a", "as", "o", "os", "de", "do", "da", "dos", "das",
            "em", "no", "na", "nos", "nas", "por", "para", "e",
            "que", "com", "sem", "um", "uma", "uns", "umas", "são",
            "se", "foi", "é", "ao"
        }



        palavras = texto.strip().split()
        palavras_validas = [p for p in palavras if p.lower() not in IGNORAR and len(p) > 3]
        
        if not palavras_validas:
            return palavras[len(palavras) // 2]  # fallback: palavra do meio
        
        # Escolhe a palavra mais longa
        return max(palavras_validas, key=len)

