import pandas as pd
from config import Config
from datetime import datetime

class AnalisadorPerformance:
    def __init__(self):
        self.carregar_configuracoes()
        self.carregar_dados()
        
    def carregar_configuracoes(self):
        """Carrega configurações do sistema"""
        self.pesos = Config.PESOS
        self.limites = Config.LIMITES
        self.metricas = Config.carregar_metricas()
    
    def carregar_dados(self):
        """Carrega dados dos arquivos configurados"""
        self.funcionarios = pd.read_csv(Config.FUNCIONARIOS_PATH)
        self.vendas = pd.read_csv(Config.VENDAS_PATH)
    
    def calcular_scores(self):
        """Calcula os scores de performance"""
        dados_vendas = self.vendas.groupby('Vendedor').agg({
            'Valor': 'sum',
            'Custo': 'sum'
        }).reset_index()
        
        dados_vendas['Lucro'] = dados_vendas['Valor'] - dados_vendas['Custo']
        dados_vendas['Margem'] = (dados_vendas['Lucro'] / dados_vendas['Valor']) * 100
        
        dados_completos = pd.merge(
            self.funcionarios, 
            dados_vendas, 
            left_on='Nome', 
            right_on='Vendedor', 
            how='left'
        ).fillna(0)
        
        # Cálculo do score usando pesos do config
        dados_completos['Score'] = (
            (dados_completos['Projetos_Concluidos']/dados_completos['Horas_Trabalhadas']) * 100 * self.pesos['produtividade'] +
            dados_completos['Feedback_Cliente'] * 20 * self.pesos['satisfacao'] +
            dados_completos['Pontos_Competencia'] * self.pesos['competencia'] +
            dados_completos['Margem'] * self.pesos['lucro']
        )
        
        # Classificação baseada nos limites configurados
        dados_completos['Status'] = pd.cut(
            dados_completos['Score'],
            bins=[0, self.limites['alerta'], self.limites['aprovacao'], 100],
            labels=['Crítico', 'Atenção', 'Excelente']
        )
        
        return dados_completos

if __name__ == "__main__":
    analisador = AnalisadorPerformance()
    resultado = analisador.calcular_scores()
    print(resultado[['Nome', 'Cargo', 'Score', 'Status']].sort_values('Score', ascending=False))