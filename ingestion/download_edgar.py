import argparse
import json
import os
import time
import urllib.request
from pathlib import Path


EMPRESAS = {
    "macys": "0000794367",
    "target": "0000027419",
    "walmart": "0000104169",
}

BASE_URL = "https://data.sec.gov/api/xbrl/companyfacts/CIK{cik}.json"


def baixar_companyfacts(cik: str, user_agent: str, destino: Path) -> None:
    url = BASE_URL.format(cik=cik.zfill(10))
    requisicao = urllib.request.Request(url, headers={"User-Agent": user_agent})

    with urllib.request.urlopen(requisicao, timeout=30) as resposta:
        dados = json.loads(resposta.read().decode("utf-8"))

    destino.parent.mkdir(parents=True, exist_ok=True)
    destino.write_text(json.dumps(dados, ensure_ascii=False), encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Baixa os fatos XBRL da SEC EDGAR."
    )
    parser.add_argument(
        "--user-agent",
        default=os.getenv("SEC_USER_AGENT"),
        help="User-Agent identificavel exigido pela SEC, com nome e contato.",
    )
    parser.add_argument(
        "--base",
        type=Path,
        default=Path("data/raw/edgar"),
        help="Diretorio base dos arquivos baixados.",
    )
    args = parser.parse_args()

    if not args.user_agent:
        parser.error(
            "Informe --user-agent ou configure SEC_USER_AGENT "
            "(ex.: 'MeuProjeto nome@exemplo.com')."
        )

    for empresa, cik in EMPRESAS.items():
        destino = args.base / empresa / f"companyfacts_{cik}.json"
        print(f"Baixando {empresa} (CIK {cik})...")
        baixar_companyfacts(cik, args.user_agent, destino)
        print(f"  -> {destino}")
        time.sleep(0.1)

    print("Download EDGAR concluido!")


if __name__ == "__main__":
    main()
