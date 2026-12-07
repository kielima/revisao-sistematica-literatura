// Gera o PNG da Figura do Apêndice II (fluxo n8n) a partir do SVG. Uso: node apendiceII_render.js
const path = require('path'); const {chromium} = require('playwright');
(async () => { const b = await chromium.launch();
  const p = await b.newPage({viewport: {width: 900, height: 940}, deviceScaleFactor: 3});
  await p.goto('file://' + path.join(__dirname, 'apendiceII_fluxo_n8n.svg'));
  await p.screenshot({path: path.join(__dirname, 'apendiceII_fluxo_n8n.png')}); await b.close(); })();
