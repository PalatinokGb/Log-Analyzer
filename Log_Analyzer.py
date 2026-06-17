import re
import sys
from collections import Counter
from pathlib import Path


def analyze_log(file_path: str) -> dict:
    """Analisa um ficheiro de log do servidor (padrão Apache/Nginx) e extrai métricas.

    Returns:
        dict: Estatísticas extraídas do log.
    """
    path = Path(file_path)
    if not path.exists():
        raise FileNotFoundError(f"O ficheiro {file_path} não foi encontrado.")

    # Regex padrão para Combined Log Format (IP, Status, URL)
    log_pattern = re.compile(
        r'(?P<ip>\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}).*?"\w+ (?P<url>.*?) HTTP/.*?" (?P<status>\d{3})'
    )

    ips = []
    urls = []
    status_codes = []

    with open(path, "r", encoding="utf-8") as file:
        for line in file:
            match = log_pattern.match(line)
            if match:
                data = match.groupdict()
                ips.append(data["ip"])
                urls.append(data["url"])
                status_codes.append(data["status"])

    return {
        "total_requests": len(ips),
        "top_ips": Counter(ips).most_common(5),
        "top_urls": Counter(urls).most_common(5),
        "status_counts": Counter(status_codes),
    }


def main():
    print("=== Analisador de Logs de Servidor ===")
    file_path = input("Introduza o caminho para o ficheiro de log (ex: access.log): ")

    if not file_path:
        print("[-] Erro: Caminho não especificado.")
        return

    try:
        metrics = analyze_log(file_path)

        print("\n" + "=" * 40)
        print(f"Resultados da Análise (Total de Linhas Processadas: {metrics['total_requests']})")
        print("=" * 40)

        print("\n[+] Top 5 Endereços IP mais ativos:")
        for ip, count in metrics["top_ips"]:
            print(f"  - {ip}: {count} requisições")

        print("\n[+] Top 5 Páginas mais visitadas:")
        for url, count in metrics["top_urls"]:
            print(f"  - {url}: {count} acessos")

        print("\n[+] Códigos de Status HTTP:")
        for status, count in metrics["status_counts"].items():
            print(f"  - {status}: {count} vezes")

    except FileNotFoundError as e:
        print(f"[-] {e}", file=sys.stderr)
    except Exception as e:
        print(f"[-] Ocorreu um erro inesperado: {e}", file=sys.stderr)
    finally:
        # Mantém a janela aberta até pressionar Enter
        input("\nPressione Enter para sair...")


if __name__ == "__main__":
    main()
