const files = [
  "./",
  "vendor/speech-worker.js",
  "app.js",
  "core.js",
  "index.html",
  "manifest.webmanifest",
  "mark.svg",
  "read.js",
  "style.css",
  "sw.js",
  "vendor/ara.traineddata.gz",
  "vendor/eng.traineddata.gz",
  "vendor/index.js",
  "vendor/model.tar.gz",
  "vendor/pdf.min.mjs",
  "vendor/pdf.worker.min.mjs",
  "vendor/tesseract-core-lstm.wasm.js",
  "vendor/tesseract-core-simd-lstm.wasm.js",
  "vendor/tesseract.min.js",
  "vendor/urd.traineddata.gz",
  "vendor/vosk.js",
  "vendor/worker.min.js",
];
const key = "skillvoryn-v010";
self.addEventListener("install", (e) =>
  e.waitUntil(caches.open(key).then((c) => c.addAll(files))),
);
self.addEventListener("fetch", (e) => {
  if (
    e.request.method === "GET" &&
    e.request.url.startsWith(self.registration.scope)
  )
    e.respondWith(
      caches
        .open(key)
        .then((c) => c.match(e.request))
        .then((r) => r || fetch(e.request)),
    );
});
