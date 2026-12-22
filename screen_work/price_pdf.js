// node price_pdf.js in.html out.pdf
const {chromium} = require('playwright');
(async () => { const b = await chromium.launch(), p = await b.newPage(); await p.goto('file://' + process.argv[2]);
  await p.pdf({path: process.argv[3], preferCSSPageSize: true, printBackground: true, displayHeaderFooter: true, headerTemplate: '<span></span>', footerTemplate: '<div style="font:8pt Carlito,sans-serif;color:#5d6d6b;width:100%;padding:0 12mm;text-align:right">Prices read 22 December 2026 (UTC) · page <span class="pageNumber"></span> of <span class="totalPages"></span></div>'});
  await b.close(); })();
