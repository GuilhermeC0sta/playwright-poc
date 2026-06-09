import time
from playwright.sync_api import sync_playwright

def executar_poc():
    # Iniciamos o Playwright usando o gerenciador de contexto
    with sync_playwright() as p:
        print("🤖 Iniciando o navegador...")
        # headless=False para você ver o robô trabalhando. Mude para True em produção.
        browser = p.chromium.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()

        print("🌐 Acessando o portal de buscas do INPI...")
        # URL direta para o sistema de pesquisa
        page.goto("https://busca.inpi.gov.br/pePI/servlet/LoginController?action=login")

        # Como o INPI às vezes exige clicar em 'Continuar' ou 'Pesquisa' antes...
        # Vamos clicar no botão/link "Marcas"
        print("🔍 Clicando em 'Marcas'...")
        #page.locator("area").first.click()
        page.goto("https://busca.inpi.gov.br/pePI/jsp/marcas/Pesquisa_num_processo.jsp")
        page.get_by_role("link", name="Marca").click()

        # O site do INPI usa uma estrutura de frames/tabelas antiga. 
        # Vamos esperar o campo de digitação do termo de pesquisa aparecer.
        # Geralmente o primeiro campo de texto é o termo de busca.
        print("⌨️ Preenchendo o termo de busca...")
        
        # Aqui selecionamos o campo de texto pelo atributo 'name' comum no formulário do INPI
        # Nota: Se o site mudar, usamos o 'codegen' para capturar o seletor exato.
        page.locator("input[name=\"marca\"]").fill("Amazon")
        page.locator("input[name=\"marca\"]").press("Enter")

        print("🚀 Clicando em Pesquisar...")
        # Clica no botão de pesquisar (geralmente um input de imagem ou submit)
        #page.get_by_role("button", name="pesquisar »").click()

        # Aguarda a página de resultados carregar (esperando 5 segundos para garantir)
        print("⏳ Aguardando os resultados...")
        time.sleep(5)

        # Tira um print screen do resultado para provar que funcionou!
        page.screenshot(path="resultado_inpi.png", full_page=True)
        print("📸 Print da tela salvo como 'resultado_inpi.png'!")

        # Fecha o navegador
        context.close()
        browser.close()

if __name__ == "__main__":
    executar_poc()
