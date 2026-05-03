import argparse
from app.pipelines.pdf_pipeline import PDFPipeline


def main():
    parser = argparse.ArgumentParser(description="PDF Pipeline")

    parser.add_argument("--file", type=str)
    parser.add_argument("--dir", type=str)
    parser.add_argument("--chunk_size", type=int, default=300)
    parser.add_argument("--overlap", type=int, default=50)

    args = parser.parse_args()

    if not args.file and not args.dir:
        print("❌ Harus Isi --file atau --dir")
        return

    pipeline = PDFPipeline(
        chunk_size=args.chunk_size,
        overlap=args.overlap
    )

    if args.file:
        pipeline.process_file(args.file)

    if args.dir:
        pipeline.process_directory(args.dir)


if __name__ == "__main__":
    main()
