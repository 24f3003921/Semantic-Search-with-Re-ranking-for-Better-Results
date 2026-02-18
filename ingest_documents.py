"""
Document ingestion script.

This script reads your 83 news documents (from .txt, .json, or .md files)
and creates a documents.json file in the format expected by app.py.

Usage:
    python ingest_documents.py --source /path/to/documents --output documents.json
"""

import json
import argparse
import logging
from pathlib import Path
from typing import List, Dict

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def read_text_file(path: Path) -> str:
    """Read a text file."""
    try:
        return path.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        return path.read_text(encoding="latin-1")

def read_json_file(path: Path) -> Dict:
    """Read a JSON file."""
    data = json.loads(path.read_text(encoding="utf-8"))
    if isinstance(data, dict):
        return data
    elif isinstance(data, list) and len(data) > 0:
        return data[0]  # If list, take first item
    return {"content": str(data)}

def ingest_documents(source_dir: Path, output_file: Path) -> None:
    """
    Ingest documents from source directory.

    Supports:
    - .txt files (treated as plain text content)
    - .json files (must have 'content' or compatible key)
    - .md files (treated as plain text)

    Expected format for JSON:
    {
        "content": "document text...",
        "source": "optional source name",
        "title": "optional title"
    }
    """
    if not source_dir.is_dir():
        raise ValueError(f"Source directory not found: {source_dir}")

    documents = []
    doc_id = 0

    # Supported extensions
    extensions = {".txt", ".json", ".md"}

    # Collect all files
    files = sorted([f for f in source_dir.rglob("*") if f.suffix.lower() in extensions])

    if not files:
        logger.warning(f"No documents found in {source_dir}")
        return

    logger.info(f"Found {len(files)} documents")

    for file_path in files:
        try:
            logger.info(f"  Processing {file_path.name}...")

            if file_path.suffix.lower() == ".json":
                content_data = read_json_file(file_path)
                content = content_data.get("content", content_data.get("text", ""))
                source = content_data.get("source", file_path.stem)
                title = content_data.get("title", file_path.stem)
            else:
                # .txt and .md files
                content = read_text_file(file_path)
                source = file_path.stem
                title = file_path.stem

            if not content or not content.strip():
                logger.warning(f"  Skipping {file_path.name}: empty content")
                continue

            # Clean up content
            content = content.strip()

            doc = {
                "id": doc_id,
                "content": content,
                "source": source,
                "title": title,
                "filename": file_path.name
            }

            documents.append(doc)
            doc_id += 1

        except Exception as e:
            logger.error(f"  Error processing {file_path}: {e}")

    logger.info(f"Loaded {len(documents)} documents")

    # Write output
    output_file.write_text(
        json.dumps(documents, indent=2, ensure_ascii=False),
        encoding="utf-8"
    )

    logger.info(f"✓ Wrote {len(documents)} documents to {output_file}")

def main():
    parser = argparse.ArgumentParser(
        description="Ingest news documents into documents.json"
    )
    parser.add_argument(
        "--source",
        type=Path,
        default=Path("./documents_raw"),
        help="Source directory containing .txt/.json/.md files"
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=Path("documents.json"),
        help="Output JSON file path"
    )

    args = parser.parse_args()

    try:
        ingest_documents(args.source, args.output)
        logger.info("✓ Ingestion complete")
    except Exception as e:
        logger.error(f"Ingestion failed: {e}")
        raise

if __name__ == "__main__":
    main()
