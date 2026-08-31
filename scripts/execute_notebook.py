"""Execute do zero, falhe em erros e salve todas as saídas no notebook."""

from pathlib import Path
import sys

import nbformat
from nbclient import NotebookClient
from nbconvert import HTMLExporter
from jupyter_client.kernelspec import KernelSpecManager

ROOT = Path(__file__).resolve().parents[1]
NOTEBOOK = ROOT / "RyanPabloCorreaDePaula_rm570587_pbl_fase4.ipynb"


def main():
    notebook = nbformat.read(NOTEBOOK, as_version=4)
    # Use exatamente o interpretador que executa este script, sem instalar um
    # kernel global e sem depender de caminhos da máquina que criou a entrega.
    spec = KernelSpecManager().get_kernel_spec("python3")
    spec.argv = [sys.executable, "-m", "ipykernel_launcher", "-f", "{connection_file}"]
    client = NotebookClient(
        notebook, timeout=600, kernel_name="python3", allow_errors=False,
        resources={"metadata": {"path": str(ROOT)}},
    )
    client.create_kernel_manager()
    client.km._kernel_spec = spec
    client.execute()
    nbformat.validate(notebook)
    nbformat.write(notebook, NOTEBOOK)
    exporter = HTMLExporter()
    exporter.exclude_input_prompt = True
    html, _ = exporter.from_notebook_node(notebook)
    # A cópia HTML fica um nível abaixo do notebook original.
    html = html.replace('href="README.md"', 'href="../README.md"')
    (ROOT / "reports" / "notebook.html").write_text(html, encoding="utf-8")
    code_cells = [cell for cell in notebook.cells if cell.cell_type == "code"]
    assert all(cell.execution_count is not None for cell in code_cells)
    assert not any(output.output_type == "error" for cell in code_cells for output in cell.outputs)
    print(f"OK: {len(code_cells)} células de código executadas sem erros.")


if __name__ == "__main__":
    main()
