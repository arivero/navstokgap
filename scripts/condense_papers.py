"""Join the original thirteen September PDFs from their common Git revision."""
from io import BytesIO
from pathlib import Path
from subprocess import check_output

from pypdf import PdfWriter

ROOT = Path(__file__).resolve().parents[1]
REVISION = "e97053b9f66811ec9c640910bc0f8b443d61c2fd"

PAPERS = [
    "action-gap-foundations",
    "time-refinement",
    "regulator-limits",
    "classical-action-field",
    "collision-action-relaxation",
    "cut-point-consistency",
    "physical-cut-speed",
    "telegraph-return-bridge",
    "composition-universality",
    "bridge-crossover",
    "checkerboard-dynamics",
    "susceptibility-gap",
    "bounded-acceleration-return",
]


def main():
    writer = PdfWriter()
    for paper in PAPERS:
        pdf = check_output(
            ["git", "show", f"{REVISION}:out/papers/{paper}.pdf"], cwd=ROOT
        )
        writer.append(BytesIO(pdf))
    out_path = ROOT / "papers" / "2026-09" / "condensed-papers.pdf"
    with out_path.open("wb") as handle:
        writer.write(handle)
    print(f"Built {out_path} from {len(PAPERS)} papers.")


if __name__ == "__main__":
    main()
