# Log-Analyzer

Um analisador estatístico de ficheiros de log do servidor Web (padrão Apache/Nginx) usando expressões regulares eficientes em Python.

# Características
- Extração precisa de IPs, URLs e códigos de status HTTP.
- Utilização de `Counter` da biblioteca `collections` para análise estatística de alta performance.
- Suporta ficheiros de logs volumosos de forma linear.

# Como Executar
1. Certifique-se de que tem um ficheiro `.log` (ex: `access.log`) no diretório.
2. Execute:
   python Log_Analyzer.py
