# Distribution and attribution

The original Skillvoryn code is available under the MIT license in LICENSE. The desktop and browser bundles contain third-party works. Preserve their notices and applicable terms on redistribution.

- The reference project is [Skill Seekers](https://github.com/yusufkaraaslan/Skill_Seekers) by Yusuf Karaaslan, copyright 2025, MIT. This independent implementation uses a different name, interface and code. The original license is included for reference. No upstream logo, examples, documentation corpus, or Python implementation was packaged. No affiliation or endorsement is claimed.
- Go 1.27.5 runtime and standard library, The Go Authors, BSD three-clause. See licenses/Go.txt.
- fflate 0.8.2, Arjun Barrett, MIT. See licenses/fflate.txt.
- Mozilla PDF.js via pdfjs-dist 4.10.38, Apache 2.0. Core and worker files only. See licenses/PDFjs.txt.
- Tesseract.js 6.0.1, Tesseract.js-core 6.0.0 LSTM WebAssembly builds, Apache 2.0. Includes browser dependencies. See licenses/TesseractJS.txt, Apache-2.0.txt, worker and dependency notices.
- @tesseract.js-data/eng, ara, urd 1.0.0 wrappers by Balearica are marked MIT. The bundled 4.0.0_best_int trained data is treated as Tesseract language data subject to Apache 2.0. See [tessdata](https://github.com/tesseract-ocr/tessdata) and [language packages](https://github.com/naptha/tessdata).
- vosk-browser 0.0.8 by Ciaran O'Reilly, Vosk API and Kaldi speech engine, Apache 2.0. UUID license included. Modified to separate the bundled worker from the loader. The browser packer adapts worker and model URLs for local file use. The generated HTML embeds dependencies and redirects OCR worker requests to packaged data.
- [Vosk small US English 0.15](https://alphacephei.com/vosk/models/vosk-model-small-en-us-0.15.zip), copyright 2020 Alpha Cephei Inc, Apache 2.0 per [model catalog](https://alphacephei.com/vosk/models). Original ZIP SHA-256 30f26242c4eb449f948e42cb302dd7a686cb29a3423a8367f99ff41780942498. Model directory renamed to model and repacked as tar.gz. See licenses/Vosk-model.txt.
- No product trademarks, operating-system voices, external service rights, user documents or third-party model rights are granted by this project's license. A model's source code, weights, data and voices can have different terms. Verify the exact files and allowed uses before distribution or synthesis.

This is a technical inventory. Independently verify nested WebAssembly dependency notices, model provenance, local privacy obligations and any commercial branding before public release. Trademark availability for Skillvoryn has not been established. Check WIPO, the Saudi Authority for Intellectual Property and other target registries, including similar spellings and relevant software classes. Use only authorized sources and review copyright, contractual confidentiality, website terms and any required attribution before sharing generated skills.
