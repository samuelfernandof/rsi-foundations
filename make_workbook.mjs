import fs from 'node:fs/promises';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { Workbook, SpreadsheetFile } from '@oai/artifact-tool';
const root=path.dirname(fileURLToPath(import.meta.url));
const data=JSON.parse(await fs.readFile(path.join(root,'data/analytical_data.json'),'utf8'));
const empirical=JSON.parse(await fs.readFile(path.join(root,'data/empirical_data.json'),'utf8'));
const wb=Workbook.create();
const readme=wb.worksheets.add('ReadMe');
readme.showGridLines=false;
const notes=[
 ['RSI foundations','Numerical plots: analytical models, GEPA and HyperAgents endpoints'],
 ['Data types','Analytical sheets contain deterministic calculations. GEPA and HyperAgents contain results transcribed from primary studies.'],
 ['Units','Dimensionless unless the column states uses, rounds, transitions, or common value units.'],
 ['Reproduction','Run make_figures.py and make_empirical_figures.py. The workbook preserves the plotted numerical values.'],
 ['Interpretation','Analytical curves are not forecasts. Empirical studies use different tasks and budgets and are not pooled.'],
 ...Object.entries(data).map(([name,d])=>[name,d.formula]),
 ['Provenance','Original calculations for the manuscript. Equations and assumptions appear in Sections 7 and 8.'],
 ['Cutoff','2026-12-17']
];
readme.getRange(`A1:B${notes.length}`).values=notes;
readme.getRange(`A1:B${notes.length}`).format.font={name:'Arial',size:10};
readme.getRange(`A1:B${notes.length}`).format.verticalAlignment='center';
readme.getRange('A1:B1').format.font={name:'Arial',size:12,bold:true,color:'#19394C'};
readme.getRange(`A1:A${notes.length}`).format.columnWidth=35;
readme.getRange(`B1:B${notes.length}`).format.columnWidth=95;
readme.getRange(`B2:B${notes.length}`).format.wrapText=true;
readme.getRange(`A2:B${notes.length}`).format.rowHeight=34;
readme.tabColor='#737B80';
for(const [name,d] of Object.entries(data)) {
 const sheet=wb.worksheets.add(name);sheet.showGridLines=false;
 const rows=[d.columns,...d.rows],nc=d.columns.length,last=String.fromCharCode(64+nc);
 const used=sheet.getRange(`A1:${last}${rows.length}`);
 used.values=rows;used.format.font={name:'Arial',size:10};
 used.format.columnWidth=27;used.format.rowHeight=17;
 sheet.getRange(`A1:${last}1`).format.fill='#19394C';
 sheet.getRange(`A1:${last}1`).format.font={name:'Arial',size:10,bold:true,color:'#FFFFFF'};
 sheet.getRange(`A1:${last}1`).format.wrapText=true;
 sheet.getRange(`A1:${last}1`).format.rowHeight=32;
 sheet.getRange(`A2:${last}${rows.length}`).setNumberFormat('0.000000');
 if(name!=='Bottleneck'&&name!=='Power growth')sheet.getRange(`A2:A${rows.length}`).setNumberFormat('0');
 sheet.freezePanes.freezeRows(1);
}
for(const [name,d] of Object.entries(empirical)) {
 const sheet=wb.worksheets.add(name);sheet.showGridLines=false;
 const nc=d.columns.length,last=String.fromCharCode(64+nc),end=5+d.rows.length;
 const area=sheet.getRange(`A1:${last}${end}`);
 area.format.font={name:'Arial',size:10};area.format.columnWidth=23;
 area.format.verticalAlignment='center';area.format.rowHeight=23;
 sheet.getRange('A1').values=[[name+' reported results']];
 sheet.getRange('A1').format.font={name:'Arial',size:12,bold:true,color:'#19394C'};
 const sourceParts=d.source.split(' https://');
 sheet.getRange('A2').values=[['Source']];sheet.getRange('B2').values=[[sourceParts[0]]];
 sheet.getRange('B3').values=[['https://'+sourceParts[1]]];
 const noteLines=d.notes.match(/.{1,100}(?:\s|$)/g);
 sheet.getRange('A14').values=[['Protocol']];
 sheet.getRange(`B14:B${13+noteLines.length}`).values=noteLines.map(x=>[x.trim()]);
 sheet.getRange(`A14:B${13+noteLines.length}`).format.font={name:'Arial',size:10};
 // Source and protocol text may flow through otherwise empty cells.
 sheet.getRange('B2:B3').format.wrapText=false;
 sheet.getRange(`A5:${last}${end}`).values=[d.columns,...d.rows];
 const hdr=sheet.getRange(`A5:${last}5`);hdr.format.fill='#19394C';
 hdr.format.font={name:'Arial',size:10,bold:true,color:'#FFFFFF'};
 hdr.format.wrapText=true;hdr.format.rowHeight=34;
 sheet.getRange(`B6:${last}${end}`).setNumberFormat(name==='GEPA'?'0.00':'0.000');
 sheet.getRange(name==='GEPA'?`D6:E${end}`:`E6:F${end}`).setNumberFormat('#,##0');
 sheet.getRange(`A1:A${end}`).format.columnWidth=30;
}
await wb.recalculate();
console.log((await wb.inspect({kind:'region',sheetId:'GEPA',range:'A5:E11',maxChars:2000,tableMaxRows:7,tableMaxCols:5})).ndjson);
console.log((await wb.inspect({kind:'match',searchTerm:'#REF!|#DIV/0!|#VALUE!|#NAME\\?|#NUM!',options:{useRegex:true,maxResults:20},summary:'Formula error scan'})).ndjson);
const out=await SpreadsheetFile.exportXlsx(wb);
await out.save(path.join(root,'data/figure_data.xlsx'));
for(const name of ['ReadMe',...Object.keys(data),...Object.keys(empirical)]) {
 const preview=await wb.render({sheetName:name,range:name==='ReadMe'?'A1:B12':name==='GEPA'?'A1:F17':name==='HyperAgents'?'A1:G17':'A1:E10',scale:1,format:'png'});
 await fs.writeFile(path.join(root,'data','preview_'+name.replaceAll(' ','_')+'.png'),new Uint8Array(await preview.arrayBuffer()));
}
console.log('Workbook exported and rendered.');
