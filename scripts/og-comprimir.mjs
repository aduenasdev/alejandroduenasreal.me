// node scripts/og-comprimir.mjs <entrada.png> <salida.png>: PNG de paleta (pocos colores planos), mucho más ligero.
import sharp from 'sharp';
const [entrada, salida] = process.argv.slice(2);
const info = await sharp(entrada).png({ palette: true, colors: 128, quality: 90, effort: 10, compressionLevel: 9 }).toFile(salida);
console.log(`${salida}: ${info.width}×${info.height}, ${(info.size / 1024).toFixed(1)} KB`);
