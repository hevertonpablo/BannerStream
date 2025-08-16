import os
from app.render import render_template_to_image

def test_render_template_to_image():
    template_name = "template1.html"
    context = {
        "headline": "🔥 OFERTA IMPERDÍVEL! 50% OFF",
        "product_info": {
            "title": "Conjunto Body Maiô Engana Mamãe com Pareô Saída de Banho Canga de PraiaPlus Size Moda Maior",
            "price": "R$ 199,90",
            "commission": "8,5%"
        }
    }
    output_path = "/tmp/test_headline.png"
    result = render_template_to_image(template_name, context, output_path)
    assert os.path.exists(result)
    os.remove(result)
