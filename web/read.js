"use strict";
const Reader = (() => {
  const vendor = new URL("./vendor/", location.href).href;
  let worker, lang;
  async function scan(image, code) {
    if (!worker || lang !== code) {
      await stop();
      worker = await Tesseract.createWorker(code, 1, {
        workerPath: vendor + "worker.min.js",
        corePath: vendor,
        langPath: vendor,
        cacheMethod: "none",
      });
      lang = code;
    }
    return (await worker.recognize(image)).data.text;
  }
  async function stop() {
    if (worker) await worker.terminate();
    worker = null;
  }
  async function pdf(bytes, code, progress) {
    const lib = await import("./vendor/pdf.min.mjs");
    lib.GlobalWorkerOptions.workerSrc = vendor + "pdf.worker.min.mjs";
    const doc = await lib.getDocument({
      data: bytes,
      isEvalSupported: false,
      maxImageSize: 20000000,
      stopAtErrors: true,
    }).promise;
    try {
      if (doc.numPages > 120)
        throw Error("Split PDF into sections of 120 pages or less");
      let text = "";
      for (let i = 1; i <= doc.numPages; i++) {
        progress("Reading page " + i + " of " + doc.numPages);
        const page = await doc.getPage(i),
          items = (await page.getTextContent()).items;
        let t = items
          .map((a) => (a.str || "") + (a.hasEOL ? "\n" : " "))
          .join("")
          .trim();
        if (!t || code.startsWith("!")) {
          const v = page.getViewport({ scale: 1 }),
            view = page.getViewport({
              scale: Math.min(2, 2600 / Math.max(v.width, v.height)),
            });
          const c = document.createElement("canvas");
          c.width = view.width;
          c.height = view.height;
          await page.render({
            canvasContext: c.getContext("2d"),
            viewport: view,
          }).promise;
          t = await scan(c, code.replace("!", ""));
          c.width = 0;
        }
        if (t.trim()) text += "\n\n[Page " + i + "]\n" + t;
        page.cleanup();
        if (text.length > 3000000)
          throw Error("Split the PDF into smaller files");
      }
      return text;
    } finally {
      await doc.destroy();
    }
  }
  const textFile =
    /\.(txt|md|mdx|rst|csv|tsv|jsonl?|ya?ml|toml|xml|html?|js|jsx|ts|tsx|py|go|rs|java|c|cpp|cs|php|rb|lua|swift|sql|css|sh|kt|dart|tex|adoc|log)$|^(license|readme|notice)$/i;
  function decode(b, n) {
    let t = new TextDecoder("utf-8", { fatal: true }).decode(b);
    if (t.includes("\0")) throw Error("Binary file");
    if (/\.html?$/i.test(n)) {
      const tmp = document.createElement("template");
      tmp.innerHTML = t;
      tmp.content
        .querySelectorAll("script,style,nav,footer,iframe,object")
        .forEach((x) => x.remove());
      tmp.content
        .querySelectorAll("p,div,br,li,h1,h2,h3,pre,tr")
        .forEach((x) => x.append("\n"));
      t = tmp.content.textContent;
    }
    return t;
  }
  function parts(bytes, ext) {
    let size = 0,
      count = 0;
    return fflate.unzipSync(bytes, {
      filter: (f) => {
        if (
          f.name
            .split("/")
            .some(
              (p) =>
                p.startsWith(".") ||
                ["node_modules", "dist", "vendor", "__pycache__"].includes(p),
            )
        )
          return false;
        if (
          !(ext === "zip"
            ? textFile.test(f.name.split("/").pop())
            : /^(word\/document|ppt\/slides\/slide\d+|xl\/(sharedStrings|worksheets\/sheet\d+))\.xml$/.test(
                f.name,
              ))
        )
          return false;
        size += f.originalSize;
        if (size > 20000000 || f.originalSize > 6000000 || ++count > 400)
          throw Error("Archive exceeds safe import limits");
        return true;
      },
    });
  }
  function office(files) {
    const parse = (n) => {
      const doc = new DOMParser().parseFromString(
        decode(files[n], n),
        "application/xml",
      );
      if (doc.querySelector("parsererror")) throw Error("Invalid Office XML");
      return doc;
    };
    const tags = (x, t) => Array.from(x.getElementsByTagNameNS("*", t));
    const strings = files["xl/sharedStrings.xml"]
      ? tags(parse("xl/sharedStrings.xml"), "si").map((x) => x.textContent)
      : [];
    return Object.keys(files)
      .sort((a, b) => a.localeCompare(b, "en", { numeric: true }))
      .filter((n) => !n.includes("sharedStrings"))
      .map((n) => {
        const doc = parse(n);
        let lines = n.startsWith("xl/")
          ? tags(doc, "row").map((r) =>
              tags(r, "c")
                .map((c) => {
                  const v =
                    tags(c, "v")[0]?.textContent ??
                    tags(c, "is")[0]?.textContent ??
                    "";
                  return (
                    c.getAttribute("r") +
                    "=" +
                    (c.getAttribute("t") === "s" ? strings[v] : v)
                  );
                })
                .join("\t"),
            )
          : tags(doc, "p").map((p) =>
              tags(p, "t")
                .map((t) => t.textContent)
                .join(""),
            );
        return lines.join("").trim() ? "[" + n + "]\n" + lines.join("\n") : "";
      })
      .join("\n\n");
  }
  async function read(f, code, progress, add) {
    if (f.size > 40000000) throw Error("40 MB file limit");
    const name = f.webkitRelativePath || f.name,
      ext = f.name.split(".").pop().toLowerCase();
    if (/^(png|jpe?g|webp|bmp)$/.test(ext))
      return add(name, await scan(f, code.replace("!", "")));
    const b = new Uint8Array(await f.arrayBuffer());
    if (ext === "pdf") return add(name, await pdf(b, code, progress));
    if (["docx", "pptx", "xlsx"].includes(ext))
      return add(name, office(parts(b, ext)));
    if (ext === "zip") {
      const list = Object.entries(parts(b, ext));
      if (!list.length) throw Error("No supported text or code in ZIP");
      for (const [path, v] of list) {
        const t = decode(v, path);
        if (t.trim()) await add(name + "/" + path, t);
      }
      return;
    }
    if (!textFile.test(f.name)) throw Error("Unsupported format");
    return add(name, decode(b, name));
  }
  return { read, stop };
})();
