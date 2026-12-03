#!/usr/bin/env python3
"""Confere os arquivos de entrega do BairroDelivery usando a biblioteca padrão."""

from pathlib import Path
from urllib.parse import unquote, urlsplit
from xml.etree import ElementTree
import re
import struct
import sys
import zipfile
import zlib


ROOT = Path(__file__).resolve().parents[2]
DIAGRAMAS = (
    "01_stakeholders", "02_eap", "03_casos_de_uso_cliente",
    "04_casos_de_uso_operacao", "05_classes", "06_sequencia_pedido",
    "07_sequencia_entrega", "08_atividades_pedido", "09_atividades_entrega",
    "10_burndown", "11_gantt", "12_precedencia",
)
OBRIGATORIOS = (
    "README.md", "CONTRIBUTING.md", "documentos/README.md",
    "documentos/BairroDelivery_ABNT.docx", "documentos/BairroDelivery_ABNT.pdf",
    "diagramas/README.md", "planejamento/README.md",
    "planejamento/registro_alteracoes.md", ".github/workflows/README.md",
    ".github/workflows/validacao.yml",
)


def conferir_png(path):
    data = path.read_bytes()
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("assinatura PNG inválida")
    pos = 8
    first = True
    has_data = False
    while pos + 12 <= len(data):
        length = struct.unpack(">I", data[pos:pos + 4])[0]
        end = pos + 12 + length
        if end > len(data):
            raise ValueError("bloco PNG incompleto")
        kind = data[pos + 4:pos + 8]
        payload = data[pos + 8:pos + 8 + length]
        expected = struct.unpack(">I", data[pos + 8 + length:end])[0]
        if zlib.crc32(kind + payload) & 0xffffffff != expected:
            raise ValueError("bloco PNG com erro de integridade")
        if first:
            if kind != b"IHDR" or length != 13:
                raise ValueError("cabeçalho PNG inválido")
            width, height = struct.unpack(">II", payload[:8])
            if not width or not height:
                raise ValueError("imagem PNG sem dimensões")
            first = False
        if kind == b"IDAT":
            has_data = True
        if kind == b"IEND":
            if length or end != len(data) or not has_data:
                raise ValueError("fim do PNG inválido")
            return
        pos = end
    raise ValueError("PNG sem bloco final")


def conferir_word(path):
    with zipfile.ZipFile(path) as archive:
        corrupt = archive.testzip()
        if corrupt:
            raise ValueError(f"parte corrompida: {corrupt}")
        for name in ("[Content_Types].xml", "word/document.xml"):
            ElementTree.fromstring(archive.read(name))


def conferir_pdf(path):
    data = path.read_bytes()
    if not data.startswith(b"%PDF-") or b"%%EOF" not in data[-2048:]:
        raise ValueError("assinatura ou marcador final do PDF ausente")


def main():
    errors = []
    required = list(OBRIGATORIOS)
    required += [f"diagramas/{name}.{ext}" for name in DIAGRAMAS for ext in ("png", "svg")]
    for relative in required:
        path = ROOT / relative
        if not path.is_file() or not path.stat().st_size:
            errors.append(f"Arquivo ausente ou vazio: {relative}")

    markdowns = sorted(path for path in ROOT.rglob("*.md") if ".git" not in path.parts)
    for path in markdowns:
        content = path.read_text(encoding="utf-8")
        if not content.strip():
            errors.append(f"Texto vazio: {path.relative_to(ROOT)}")
        for target in re.findall(r"!?\[[^\]\n]*\]\(([^\)\n]+)\)", content):
            url = urlsplit(target.strip().strip("<>"))
            if url.scheme or url.netloc or not url.path:
                continue
            destination = (path.parent / unquote(url.path)).resolve()
            if not destination.is_relative_to(ROOT) or not destination.exists():
                errors.append(f"Link local inválido em {path.relative_to(ROOT)}: {target}")

    checks = [("documentos/BairroDelivery_ABNT.docx", conferir_word),
              ("documentos/BairroDelivery_ABNT.pdf", conferir_pdf)]
    for name in DIAGRAMAS:
        checks.append((f"diagramas/{name}.png", conferir_png))
        checks.append((f"diagramas/{name}.svg", ElementTree.parse))
    for relative, check in checks:
        path = ROOT / relative
        if not path.is_file():
            continue
        try:
            result = check(path)
            if path.suffix == ".svg" and result.getroot().tag != "{http://www.w3.org/2000/svg}svg":
                raise ValueError("elemento raiz SVG inválido")
        except (OSError, ValueError, KeyError, zipfile.BadZipFile, ElementTree.ParseError) as exc:
            errors.append(f"Arquivo inválido {relative}: {exc}")

    if errors:
        print("A documentação precisa dos seguintes ajustes:", file=sys.stderr)
        for error in errors:
            print(f"- {error}", file=sys.stderr)
        return 1
    print(f"Documentação validada: {len(required)} arquivos obrigatórios, "
          f"{len(markdowns)} textos Markdown e 12 diagramas em PNG e SVG.")
    print("Verificação técnica concluída. O conteúdo e a formatação exigem revisão do documento.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
