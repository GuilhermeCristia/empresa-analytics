from config import Config
from analise import AnalisadorPerformance
from fpdf import FPDF
import matplotlib.pyplot as plt
import os
from datetime import datetime

class GeradorRelatorios:
    def __init__(self):
        self.analisador = AnalisadorPerformance()
        self.dados = self.analisador.calcular_scores()
        self.config_relatorio = Config.RELATORIO
        self.caminho_output = self.definir_caminho_output()
    
    def definir_caminho_output(self):
        """Define caminho do relatório baseado na configuração"""
        data = datetime.now().strftime('%Y-%m-%d')
        nome_arquivo = f"relatorio_{data}.{self.config_relatorio['formato']}"
        return Config.RELATORIOS_DIR / nome_arquivo
    
    def gerar_relatorio(self):
        """Gera relatório no formato configurado"""
        if self.config_relatorio['formato'] == 'pdf':
            return self.gerar_pdf()
        elif self.config_relatorio['formato'] == 'html':
            return self.gerar_html()
        else:
            raise ValueError("Formato de relatório não suportado")
    
    def gerar_pdf(self):
        """Gera relatório em PDF"""
        if self.config_relatorio['graficos']:
            self.gerar_graficos()
        
        pdf = FPDF()
        pdf.add_page()
        pdf.output(self.caminho_output)
        return self.caminho_output
    
    def gerar_html(self):
        """Gera relatório em HTML"""
        html_content = """
        <html>
            <head><title>Relatório de Performance</title></head>
            <body>
                <h1>Relatório de Performance</h1>
                <!-- Conteúdo dinâmico aqui -->
            </body>
        </html>
        """
        with open(self.caminho_output, 'w') as f:
            f.write(html_content)
        return self.caminho_output
    
    def gerar_graficos(self):
        """Gera gráficos para inclusão no relatório"""
        plt.figure(figsize=(10, 6))
        plt.savefig(Config.DASHBOARDS_DIR / 'dashboard.png')
        plt.close()

if __name__ == "__main__":
    gerador = GeradorRelatorios()
    caminho = gerador.gerar_relatorio()
    print(f"Relatório gerado em: {caminho}")