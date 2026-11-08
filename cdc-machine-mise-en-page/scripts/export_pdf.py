# Ouvre un .docx dans LibreOffice, met à jour sommaire et renvois de page, exporte en PDF.
import sys, time, subprocess, uno
from com.sun.star.beans import PropertyValue
def pv(n,v): p=PropertyValue(); p.Name=n; p.Value=v; return p
src, out = sys.argv[1], sys.argv[2]
proc = subprocess.Popen(['soffice','--headless','--invisible','--norestore','--accept=socket,host=localhost,port=2002;urp;'])
ctx=None
for _ in range(60):
    try:
        lc=uno.getComponentContext(); r=lc.ServiceManager.createInstanceWithContext('com.sun.star.bridge.UnoUrlResolver',lc)
        ctx=r.resolve('uno:socket,host=localhost,port=2002;urp;StarOffice.ComponentContext'); break
    except Exception: time.sleep(0.5)
desk=ctx.ServiceManager.createInstanceWithContext('com.sun.star.frame.Desktop',ctx)
d=desk.loadComponentFromURL(uno.systemPathToFileUrl(src),'_blank',0,(pv('Hidden',True),))
for _ in range(2):
    d.getTextFields().refresh()
    idx=d.getDocumentIndexes()
    for k in range(idx.getCount()): idx.getByIndex(k).update()
    d.refresh()
d.getTextFields().refresh()
d.storeToURL(uno.systemPathToFileUrl(out),(pv('FilterName','writer_pdf_Export'),))
if len(sys.argv)>3: d.storeToURL(uno.systemPathToFileUrl(sys.argv[3]),(pv('FilterName','MS Word 2007 XML'),))
d.close(True)
try: desk.terminate()
except Exception: pass
proc.wait(timeout=30)
