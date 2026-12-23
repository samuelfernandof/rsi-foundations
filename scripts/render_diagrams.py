"""Export the thirteen TikZ figures using the paper's preamble, with no running text."""
from pathlib import Path
from tempfile import TemporaryDirectory
from subprocess import run
import fitz

ROOT = Path(__file__).resolve().parents[1]
FIG = ROOT / 'figures'


def render():
    preamble = (ROOT / 'main.tex').read_text(encoding='utf-8').split(r'\begin{document}')[0]
    diagrams = sorted(FIG.glob('*.tex'))
    blocks = []
    for f in diagrams:
        body = r'\input{figures/' + f.name + '}'
        if f.stem == 'mechanism_matrix':
            body = r'\resizebox{.98\linewidth}{!}{' + body + '}'
        blocks.append(r'\noindent\centering ' + body + r'\par\clearpage')
    document = '\n'.join([preamble, r'\begin{document}\pagestyle{empty}', *blocks, r'\end{document}'])
    with TemporaryDirectory() as temp:
        src = Path(temp) / 'diagrams.tex'
        src.write_text(document, encoding='utf-8')
        result = run(['xelatex', '-interaction=nonstopmode', '-halt-on-error',
                      '-output-directory=' + temp, str(src)], cwd=ROOT, capture_output=True)
        if result.returncode:
            raise RuntimeError(result.stdout.decode(errors='replace')[-2200:])
        with fitz.open(Path(temp) / 'diagrams.pdf') as doc:
            if len(doc) != len(diagrams):
                raise ValueError('Each diagram must fit on its own page.')
            for page, f in zip(doc, diagrams):
                bounds = fitz.Rect()
                for kind, box in page.get_bboxlog():
                    if kind != 'ignore-text':
                        bounds |= fitz.Rect(box)
                if bounds.is_empty:
                    raise ValueError(f'No content in {f.name}')
                # Keep paths as well as text: long arrows can extend well beyond labels.
                bounds = (bounds + (-12, -12, 12, 12)) & page.rect
                with fitz.open() as out:
                    target = out.new_page(width=bounds.width, height=bounds.height)
                    target.show_pdf_page(target.rect, doc, page.number, clip=bounds)
                    out.save(f.with_suffix('.pdf'), garbage=4, deflate=True)
                    target.get_pixmap(dpi=240, alpha=False).save(f.with_suffix('.png'))
                print(f.stem)


if __name__ == '__main__':
    render()
