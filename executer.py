"""Exécution séquentielle dans un nouveau noyau. Le carnet fourni est conservé."""
from pathlib import Path
import os
import nbformat
root=Path(__file__).resolve().parent
os.chdir(root)
book=nbformat.read('oxia.ipynb',as_version=4)
for cell in book.cells:
    if cell.cell_type=='code':
        cell.outputs=[]
        cell.execution_count=None
from ipykernel.inprocess.manager import InProcessKernelManager
from IPython.utils.capture import capture_output
km=InProcessKernelManager()
km.start_kernel()
shell=km.kernel.shell
for i,cell in enumerate(book.cells):
    if cell.cell_type!='code': continue
    print(i,book.cells[i-1].source,flush=True)
    with capture_output() as cap:
        res=shell.run_cell(cell.source,store_history=True)
    if not res.success:
        print(cap.stdout,cap.stderr)
        res.raise_error()
    cell.execution_count=res.execution_count
    for name,stream in [('stdout',cap.stdout),('stderr',cap.stderr)]:
        if stream:
            cell.outputs.append(nbformat.v4.new_output('stream',name=name,text=stream))
            print(stream,flush=True)
    for out in cap.outputs:
        cell.outputs.append(nbformat.v4.new_output('display_data',data=out.data,metadata=out.metadata))
# Laisser au fil de publication le temps de terminer sa tâche de nettoyage.
import asyncio
thread=km.kernel.iopub_thread
async def terminer():
    t=getattr(thread,"_event_pipe_gc_task",None)
    if t is not None and not t.done():
        t.cancel()
        await asyncio.gather(t,return_exceptions=True)
asyncio.run_coroutine_threadsafe(terminer(),thread.io_loop.asyncio_loop).result(timeout=15)
km.shutdown_kernel()
nbformat.validate(book)
nbformat.write(book,'oxia_execute.ipynb')
