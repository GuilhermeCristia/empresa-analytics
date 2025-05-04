from config import Config
from analise import AnalisadorPerformance
import matplotlib.pyplot as plt
import seaborn as sns

class VisualizacaoDados:
    def __init__(self):
        self.dados = AnalisadorPerformance().calcular_scores() 
        self.caminho_dashboard = Config.DASHBOARDS_DIR / 'dashboard_completo.png'
    
    def criar_dashboard(self):
        """Cria dashboard visual completo"""
        try:
            plt.figure(figsize=(15, 10))
            
            # Gráfico 1 - Distribuição de Scores
            plt.subplot(2, 2, 1)
            sns.histplot(data=self.dados, x='Score', kde=True)
            plt.title('Distribuição de Performance')
            
            # Gráfico 2 - Performance por Cargo
            plt.subplot(2, 2, 2)
            sns.boxplot(data=self.dados, x='Score', y='Cargo')
            plt.title('Performance por Cargo')
            
            # Gráfico 3 - Correlação
            plt.subplot(2, 2, 3)
            sns.scatterplot(data=self.dados, x='Feedback_Cliente', y='Margem', hue='Status')
            plt.title('Feedback vs Margem')
            
            # Gráfico 4 - Top Performers
            plt.subplot(2, 2, 4)
            top10 = self.dados.nlargest(10, 'Score')
            sns.barplot(data=top10, x='Score', y='Nome')
            plt.title('Top 10 Performers')
            
            plt.tight_layout()
            plt.savefig(self.caminho_dashboard, dpi=300)
            plt.close()
            return self.caminho_dashboard
        
        except Exception as e:
            print(f"Erro ao gerar dashboard: {str(e)}")
            return None

if __name__ == "__main__":
    try:
        visualizacao = VisualizacaoDados()
        caminho = visualizacao.criar_dashboard()
        if caminho:
            print(f"Dashboard salvo em: {caminho}")
    except Exception as e:
        print(f"Erro ao executar visualização: {str(e)}")