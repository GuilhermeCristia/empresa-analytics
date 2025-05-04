import os
from pathlib import Path

class Config:
    """Classe central de configurações do sistema de análise de performance"""
    
    # ====================== PATHS ======================
    BASE_DIR = Path(__file__).resolve().parent.parent
    
    DATA_DIR = BASE_DIR / 'data'
    FUNCIONARIOS_PATH = DATA_DIR / 'funcionarios.csv'
    VENDAS_PATH = DATA_DIR / 'vendas.csv'
    METRICAS_PATH = DATA_DIR / 'metricas.json'
    
    OUTPUT_DIR = BASE_DIR / 'output'
    RELATORIOS_DIR = OUTPUT_DIR / 'relatorios'
    DASHBOARDS_DIR = OUTPUT_DIR / 'dashboards'
    
    # ================== PARÂMETROS ===================
    PESOS = {
        'produtividade': 0.3,
        'satisfacao': 0.2,
        'competencia': 0.2,
        'lucro': 0.3
    }
    
    LIMITES = {
        'aprovacao': 75,
        'alerta': 60
    }
    
    RELATORIO = {
        'formato': 'pdf',  
        'detalhamento': 'completo',  
        'graficos': True
    }
    
    # ================== VALIDAÇÃO ====================
    @classmethod
    def verificar_estrutura(cls):
        """Verifica e cria estrutura de diretórios necessária"""
        os.makedirs(cls.DATA_DIR, exist_ok=True)
        os.makedirs(cls.RELATORIOS_DIR, exist_ok=True)
        os.makedirs(cls.DASHBOARDS_DIR, exist_ok=True)
        
        arquivos_essenciais = [
            cls.FUNCIONARIOS_PATH,
            cls.VENDAS_PATH,
            cls.METRICAS_PATH
        ]
        
        for arquivo in arquivos_essenciais:
            if not arquivo.exists():
                raise FileNotFoundError(
                    f"Arquivo essencial não encontrado: {arquivo}\n"
                    f"Crie o arquivo ou ajuste o caminho em config.py"
                )
    
    @classmethod
    def carregar_metricas(cls):
        """Carrega métricas personalizadas do arquivo JSON"""
        import json
        with open(cls.METRICAS_PATH) as f:
            metricas = json.load(f)
        
        cls.PESOS = metricas.get('pesos', cls.PESOS)
        cls.LIMITES = metricas.get('limites', cls.LIMITES)
        
        return metricas


Config.verificar_estrutura()