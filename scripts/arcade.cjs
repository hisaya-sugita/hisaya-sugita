// node scripts/arcade.cjs <design-export-dir> (requires sharp 0.35).
// Use the 2x PNG exports. Each linked README region needs its own image.
// scripts/activity.py supplies the live chart in place of the preview numbers.
const fs = require('node:fs');
const { join } = require('node:path');
const sharp = require('sharp');

const sections = ['intro', 'shinsen', 'kabuka', 'deck', 'bridge', 'skills',
                  'github', 'timeline', 'contact', 'somedea'];
const cuts = {
  desktop: [0, 732, 1158, 1515, 1737, 1890, 2440, 2884, 3336, 3484, 3578],
  mobile: [0, 482, 883, 1236, 1425, 1567, 2084, 2424, 2852, 2970, 3036],
};

const output = join(__dirname, '../assets/arcade');

// GitHub rewrites theme queries on <source>, dropping any width condition.
// Select mobile by width alone, then use the embedding page's color scheme.
function mobileImage(light, dark, width, height) {
  return `<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="${width}" height="${height}" viewBox="0 0 ${width} ${height}">
<style>
  .dark { display: none }
  @media (prefers-color-scheme: dark) {
    .dark { display: inline }
    .light { display: none }
  }
</style>
<image class="light" width="${width}" height="${height}" xlink:href="data:image/webp;base64,${light.toString('base64')}"/>
<image class="dark" width="${width}" height="${height}" xlink:href="data:image/webp;base64,${dark.toString('base64')}"/>
</svg>
`;
}

async function split(layout, theme, lightImages) {
  const variant = theme === 'dark' ? 'night' : 'day';
  const src = join(process.argv[2], layout + '-' + variant + '.png');
  const { data, info } = await sharp(src).removeAlpha().raw().toBuffer({ resolveWithObject: true });
  const { width, height, channels } = info;
  const boundaries = cuts[layout];
  if (height !== boundaries.at(-1) * 2 || width !== (layout === 'desktop' ? 1536 : 720)) {
    throw Error('Unexpected export dimensions for ' + src);
  }
  for (const [i, section] of sections.entries()) {
    if (section === 'github' || (section === 'somedea' && theme === 'dark')) continue;
    const top = 2 * boundaries[i];
    const bottom = 2 * boundaries[i + 1];
    const raw = { width, height: bottom - top, channels };
    const pixels = data.subarray(top * width * channels, bottom * width * channels);
    const suffix = section === 'somedea' ? '' : '-' + theme;
    const path = join(output, section + '-' + layout + suffix + '.webp');
    const encoded = await sharp(pixels, { raw }).webp({ lossless: true, effort: 5 }).toBuffer();
    if (!pixels.equals(await sharp(encoded).raw().toBuffer())) throw Error('Pixel mismatch in ' + path);
    if (layout === 'desktop' || section === 'somedea') {
      fs.writeFileSync(path, encoded);
    } else if (theme === 'light') {
      lightImages.set(section, encoded);
    } else {
      const svg = mobileImage(lightImages.get(section), encoded, width / 2, raw.height / 2);
      fs.writeFileSync(join(output, section + '-mobile.svg'), svg);
    }
  }
}

async function main() {
  for (const layout of Object.keys(cuts)) {
    const lightImages = new Map();
    for (const theme of ['light', 'dark']) await split(layout, theme, lightImages);
  }
}

main().catch(error => { console.error(error); process.exitCode = 1; });
