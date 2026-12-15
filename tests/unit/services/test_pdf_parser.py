from unittest.mock import MagicMock

import pytest
from docling.datamodel.accelerator_options import AcceleratorDevice

from src.schemas.pdf_parser.models import ParserType, PdfContent
from src.services.pdf_parser import docling as docling_module
from src.services.pdf_parser import parser as parser_module


def test_docling_parser_uses_cpu(monkeypatch):
    converter = MagicMock()
    options = {}

    def create_converter(**kwargs):
        options.update(kwargs)
        return converter

    monkeypatch.setattr(docling_module, "DocumentConverter", create_converter)

    docling_module.DoclingParser(max_pages=30, max_file_size_mb=20)

    pipeline_options = options["format_options"][docling_module.InputFormat.PDF].pipeline_options
    assert pipeline_options.accelerator_options.device == AcceleratorDevice.CPU


@pytest.mark.asyncio
async def test_parse_pdf_runs_sync_parser_without_blocking_event_loop(monkeypatch, tmp_path):
    pdf_path = tmp_path / "paper.pdf"
    pdf_path.touch()
    expected = PdfContent(raw_text="parsed", parser_used=ParserType.DOCLING)

    class SyncParser:
        def parse_pdf(self, path):
            assert path == pdf_path
            return expected

    monkeypatch.setattr(parser_module, "DoclingParser", lambda **kwargs: SyncParser())
    service = parser_module.PDFParserService(max_pages=30, max_file_size_mb=20)

    assert await service.parse_pdf(pdf_path) is expected
