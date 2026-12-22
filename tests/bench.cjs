const q = require("../web/core.js");
(async () => {
  for (let r = 0; r < 7; r++) {
    const start = performance.now(), docs = [];
    for (let i = 0; i < 100; i++) {
      docs.push(await q.identify(i + ".txt", i + "x".repeat(50000)));
    }
    const indexed = q.indexed(docs);
    q.pack("demo", q.guide("demo", "test", indexed), indexed);
    console.log(Math.round(performance.now() - start), "ms");
  }
})();
