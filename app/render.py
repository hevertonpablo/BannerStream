from jinja2 import Environment, FileSystemLoader
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
import os

def render_template_to_image(template_name: str, context: dict, output_path: str) -> str:
    # Renderiza HTML com Jinja2
    # Loader absoluto para templates
    templates_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '../templates'))
    env = Environment(loader=FileSystemLoader(templates_dir))
    template = env.get_template(template_name)
    html_content = template.render(**context)
    html_file = '/tmp/template_render.html'
    with open(html_file, 'w') as f:
        f.write(html_content)
    # Adiciona watermark de depuração no HTML
    watermark = f"<div style='position:fixed;bottom:0;right:0;background:rgba(0,0,0,0.2);color:#fff;font-size:12px;padding:2px 8px;z-index:9999;'>TEMPLATE: {template_name}</div>"
    with open(html_file, 'a') as f:
        f.write(watermark)
    # Renderiza HTML em imagem transparente usando Selenium + headless Chrome
    chrome_options = Options()
    chrome_options.add_argument('--headless')
    chrome_options.add_argument('--disable-gpu')
    chrome_options.add_argument('--window-size=1280,720')
    chrome_options.add_argument('--force-device-scale-factor=1')
    chrome_options.add_argument('--no-sandbox')
    chrome_options.add_argument('--disable-dev-shm-usage')
    driver = webdriver.Chrome(options=chrome_options)
    driver.get('file://' + html_file)
    driver.save_screenshot(output_path)
    driver.quit()
    return output_path
