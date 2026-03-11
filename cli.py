import os
import argparse
from scripts.ingest import ingest_directory

def main():
    parser = argparse.ArgumentParser(description="Marvin Data Ingestor")
    parser.add_argument("folder", help="Caminho da pasta para indexar")
    parser.add_argument("--pattern", default="**/*.py", help="Padrão de arquivos (ex: **/*.py, **/*.pdf)")
    
    args = parser.parse_args()
    
    if not os.path.exists(args.folder):
        print(f"Erro: Pasta '{args.folder}' não encontrada.")
        return
        
    print(f"🚀 Iniciando ingestão da pasta: {args.folder}")
    ingest_directory(args.folder, file_pattern=args.pattern)
    print("✅ Processo finalizado.")

if __name__ == "__main__":
    main()
