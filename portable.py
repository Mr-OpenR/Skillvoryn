"""Generate a self-contained offline browser edition using the vendored files."""
from pathlib import Path
from prepare_model import prepare
prepare()
import re, base64, json, sys

web = Path("web")
source = (web / "index.html").read_text()
source = re.sub(r'<link .*?/>|<script .*?</script>', '', source)
source = source.replace('mark.svg', 'data:image/svg+xml;base64,' + base64.b64encode((web/'mark.svg').read_bytes()).decode())
source = source.replace('</head>', '<style>'+(web/'style.css').read_text()+'</style></head>')
payload = {p.name:base64.b64encode(p.read_bytes()).decode() for p in sorted((web/'vendor').iterdir()) if p.name not in ['index.js','tesseract.min.js','vosk.js']}
code = 'const embedded='+json.dumps(payload)+';\n'+r"""
function blob(data,type="application/javascript"){return URL.createObjectURL(new Blob([data],{type}))}
const urls={}
function asset(n){
 if(!urls[n]){
  const data=atob(embedded[n]),b=new Uint8Array(data.length)
  for(let i=0;i<data.length;i++)b[i]=data.charCodeAt(i)
  urls[n]=blob(b,n.endsWith("gz")?"application/octet-stream":"application/javascript")
  delete embedded[n]
 }
 return urls[n]
}
function ocrWorker(){
 const paths={}
 for(const n of ["eng.traineddata.gz","ara.traineddata.gz","urd.traineddata.gz","tesseract-core-lstm.wasm.js","tesseract-core-simd-lstm.wasm.js"])paths[n]="data:"+(n.endsWith("gz")?"application/octet-stream":"application/javascript")+";base64,"+embedded[n]
 return blob('const map='+JSON.stringify(paths)+';const read=self.fetch.bind(self),load=self.importScripts.bind(self);self.fetch=(u)=>read(map[u.split("/").pop()]||u);self.importScripts=(u)=>load(map[u.split("/").pop()]||u);\n'+atob(embedded["worker.min.js"]))
}
function speechWorker(){
 return blob('const modelData="'+embedded["model.tar.gz"]+'";\n'+atob(embedded["speech-worker.js"]).replace('new URL(modelUrl, location.href.replace(/^blob:/, ""))','new URL(URL.createObjectURL(new Blob([Uint8Array.from(atob(modelData),x=>x.charCodeAt(0))])))'))
}
"""
for f in ['vendor/index.js','vendor/tesseract.min.js','vendor/vosk.js','core.js','read.js','app.js']:
    js=(web/f).read_text()
    js=js.replace('vendor + "worker.min.js"', 'ocrWorker(), workerBlobURL:false').replace('import("./vendor/pdf.min.mjs")','import(asset("pdf.min.mjs"))').replace('vendor + "pdf.worker.min.mjs"', 'asset("pdf.worker.min.mjs")')
    js=js.replace('new Worker("vendor/speech-worker.js")','new Worker(speechWorker())').replace('new URL("vendor/model.tar.gz", location.href).href','"offline-model-015"')
    code+='\n;\n'+js
source=source.replace('</body>','<script>'+code.replace('</script',r'<\/script')+'</script></body>')
Path(sys.argv[1]).write_text(source,encoding="utf-8")
