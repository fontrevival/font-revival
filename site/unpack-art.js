// Published pages retain exact SVG paths in gzip payloads to keep the complete
// historical gallery within the hosting allowance. No network request is needed
// for decompression; the SVG download remains a fallback for older browsers.
function decodeSvgBase85(input) {
  // Python's Base85 alphabet with replacements for HTML markup characters.
  const alphabet = '0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz!#$%.()*+-;[=]?@^_`{|}~';
  const digits = new Int16Array(128).fill(-1);
  for (let i = 0; i < alphabet.length; i++) digits[alphabet.charCodeAt(i)] = i;
  const output = new Uint8Array(Math.floor(input.length * 4 / 5));
  let position = 0;
  for (let offset = 0; offset < input.length; offset += 5) {
    const count = Math.min(5, input.length - offset);
    let value = 0;
    for (let index = 0; index < 5; index++) {
      const digit = index < count ? digits[input.charCodeAt(offset + index)] : 84;
      if (!(digit >= 0)) throw new Error('Invalid packed SVG data');
      value = value * 85 + digit;
    }
    for (let index = 0; index < count - 1; index++) {
      output[position++] = value >>> (24 - 8 * index);
    }
  }
  return output;
}

window.revivalArtworkReady = Promise.all(
  [...document.querySelectorAll('svg[data-icon-format] script[data-packed-svg]')].map(async payload => {
    const fallback = payload.parentElement.querySelector('image[data-fallback-href]');
    if (!('DecompressionStream' in window)) {
      fallback.setAttribute('href', fallback.dataset.fallbackHref);
      return;
    }
    const encoded = payload.textContent.trim();
    const bytes = payload.dataset.packedEncoding === 'base85' ? decodeSvgBase85(encoded) :
      Uint8Array.from(atob(encoded), character => character.charCodeAt(0));
    const stream = new Blob([bytes]).stream().pipeThrough(new DecompressionStream('gzip'));
    const artwork = await new Response(stream).text();
    payload.parentElement.innerHTML = artwork;
  })
);
