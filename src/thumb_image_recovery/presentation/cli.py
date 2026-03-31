from pathlib import Path

import typer

from thumb_image_recovery.application.use_cases import is_thumb_candidate
from thumb_image_recovery.infrastructure.recovery import recover_image

app = typer.Typer(help="Recover valid images from thumbnail cache files.")


@app.command()
def recover(
    input_dir: Path = typer.Argument(..., exists=True, file_okay=False, help="Directory to scan recursively."),
    output_dir: Path = typer.Argument(..., help="Directory for recovered images."),
    pattern: str = typer.Option("thumb", "--pattern", help="Leading filename pattern to treat as a thumbnail candidate."),
) -> None:
    recovered = 0
    skipped = 0
    for path in sorted(input_dir.rglob("*")):
        if not is_thumb_candidate(path, pattern):
            continue
        result = recover_image(path, output_dir)
        if result.recovered:
            recovered += 1
            typer.echo(f"Recovered: {result.source_path.name} -> {result.output_path}")
        else:
            skipped += 1
            typer.echo(f"Skipped: {result.source_path.name} | reason: {result.reason}")
    typer.echo(f"Recovered {recovered} images, skipped {skipped}.")


def main() -> None:
    app()


if __name__ == "__main__":
    main()

