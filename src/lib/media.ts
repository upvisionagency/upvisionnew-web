// Wireframe images uploaded as Lovable assets; looked up by original file hash.
const pointers = import.meta.glob<{ url: string }>("../assets/wf/*.asset.json", {
  eager: true,
  import: "default",
});

const byName: Record<string, string> = {};
for (const [path, mod] of Object.entries(pointers)) {
  const file = path.split("/").pop() ?? "";
  byName[file.replace(".asset.json", "")] = mod.url;
}

export function media(file: string): string {
  return byName[file] ?? "";
}

// Case-study images prepared from the original site, on the site's neutral dark grey.
const refPointers = import.meta.glob<{ url: string }>("../assets/refs/*.asset.json", { eager: true, import: "default" });

export function refMedia(file: string): string {
  return refPointers[`../assets/refs/${file}.asset.json`]?.url ?? "";
}

// Ad videos: 720p MP4 pointers keyed by file name without the extension.
const videoPointers = import.meta.glob<{ url: string }>("../assets/videos/*.asset.json", { eager: true, import: "default" });
export function videoMedia(name: string): string | undefined {
  return videoPointers[`../assets/videos/${name}.mp4.asset.json`]?.url;
}

export const img = {
  logo: media("a4b550b46bf035427c1adfe2f1137918.svg"),
  clutch: media("21a8b6e8364658e249407cd83bd0d521.png"),
  google: media("2c3392b955cc4615f73ad7c80c416b61.png"),
  jan: media("jan-majek-portrait.png"),
  janPortrait: media("jan-majek-portrait.png"),
  socialAds: media("661f228469cbffa788fc30299374f426.webp"),
};

// Prepared color client marks; approved sizing stays independent of replacement artwork.
const clientPointers = import.meta.glob<{ url: string }>("../assets/clients/*.asset.json", {
  eager: true,
  import: "default",
});

export const logos = [
  { name: "Deutsche Telekom", src: clientPointers["../assets/clients/client-supplied-05.png.asset.json"]?.url ?? "", opticalWidth: 170.0, opticalRatio: "380 / 88" },
  { name: "Finanzpartner reality", src: clientPointers["../assets/clients/client-supplied-08.png.asset.json"]?.url ?? "", opticalWidth: 168.9, opticalRatio: "380 / 94" },
  { name: "SLNCO", src: clientPointers["../assets/clients/client-supplied-25.png.asset.json"]?.url ?? "", opticalWidth: 84.0, opticalRatio: "112 / 112" },
  { name: "Syngenta", src: clientPointers["../assets/clients/client-supplied-29.png.asset.json"]?.url ?? "", opticalWidth: 157.6, opticalRatio: "380 / 108" },
  { name: "Schweppes", src: clientPointers["../assets/clients/client-supplied-19.png.asset.json"]?.url ?? "", opticalWidth: 84.0, opticalRatio: "112 / 112" },
  { name: "Mattoni", src: clientPointers["../assets/clients/client-mattoni-final.svg.asset.json"]?.url ?? "", opticalWidth: 170.0, opticalRatio: "2280 / 657" },
  { name: "Annemarie Börlind", src: clientPointers["../assets/clients/client-supplied-01.png.asset.json"]?.url ?? "", opticalWidth: 115.3, opticalRatio: "211 / 112" },
  { name: "Bauer", src: clientPointers["../assets/clients/client-supplied-02.png.asset.json"]?.url ?? "", opticalWidth: 170.0, opticalRatio: "380 / 53" },
  { name: "Henima", src: clientPointers["../assets/clients/client-supplied-03.png.asset.json"]?.url ?? "", opticalWidth: 153.1, opticalRatio: "372 / 112" },
  { name: "Komparz.tv", src: clientPointers["../assets/clients/client-supplied-06.png.asset.json"]?.url ?? "", opticalWidth: 170.0, opticalRatio: "380 / 64" },
  { name: "Digfin", src: clientPointers["../assets/clients/client-supplied-07.png.asset.json"]?.url ?? "", opticalWidth: 82.7, opticalRatio: "112 / 112" },
  { name: "Gepard", src: clientPointers["../assets/clients/client-supplied-09.png.asset.json"]?.url ?? "", opticalWidth: 154.3, opticalRatio: "378 / 112" },
  { name: "Grand Castle", src: clientPointers["../assets/clients/client-supplied-10.png.asset.json"]?.url ?? "", opticalWidth: 83.2, opticalRatio: "111 / 112" },
  { name: "Hypotéka z mobilu", src: clientPointers["../assets/clients/client-supplied-11.png.asset.json"]?.url ?? "", opticalWidth: 116.4, opticalRatio: "215 / 112" },
  { name: "Devens", src: clientPointers["../assets/clients/client-supplied-12.png.asset.json"]?.url ?? "", opticalWidth: 152.7, opticalRatio: "370 / 112" },
  { name: "Lux Prešov", src: clientPointers["../assets/clients/client-supplied-13.png.asset.json"]?.url ?? "", opticalWidth: 153.7, opticalRatio: "380 / 110" },
  { name: "Poctivá limonáda", src: clientPointers["../assets/clients/client-supplied-14.png.asset.json"]?.url ?? "", opticalWidth: 110.3, opticalRatio: "193 / 112" },
  { name: "Markízy", src: clientPointers["../assets/clients/client-supplied-15.png.asset.json"]?.url ?? "", opticalWidth: 109.1, opticalRatio: "189 / 112" },
  { name: "Euro Sports", src: clientPointers["../assets/clients/client-supplied-16.png.asset.json"]?.url ?? "", opticalWidth: 116.1, opticalRatio: "214 / 112" },
  { name: "Keylight Group", src: clientPointers["../assets/clients/client-supplied-17.png.asset.json"]?.url ?? "", opticalWidth: 84.0, opticalRatio: "112 / 112" },
  { name: "Akupiercing", src: clientPointers["../assets/clients/client-supplied-18.png.asset.json"]?.url ?? "", opticalWidth: 170.0, opticalRatio: "380 / 58" },
  { name: "Lugera", src: clientPointers["../assets/clients/client-supplied-20.png.asset.json"]?.url ?? "", opticalWidth: 170.0, opticalRatio: "380 / 62" },
  { name: "OKMONT Moravia", src: clientPointers["../assets/clients/client-supplied-21.png.asset.json"]?.url ?? "", opticalWidth: 117.5, opticalRatio: "219 / 112" },
  { name: "OKMONT", src: clientPointers["../assets/clients/client-supplied-22.png.asset.json"]?.url ?? "", opticalWidth: 122.4, opticalRatio: "238 / 112" },
  { name: "RE/MAX Vista", src: clientPointers["../assets/clients/client-supplied-23.png.asset.json"]?.url ?? "", opticalWidth: 142.2, opticalRatio: "321 / 112" },
  { name: "Sentop", src: clientPointers["../assets/clients/client-supplied-24.png.asset.json"]?.url ?? "", opticalWidth: 170.0, opticalRatio: "380 / 92" },
  { name: "Solo Spirits", src: clientPointers["../assets/clients/client-supplied-26.png.asset.json"]?.url ?? "", opticalWidth: 118.5, opticalRatio: "223 / 112" },
  { name: "S.R-Weldingsteel", src: clientPointers["../assets/clients/client-supplied-27.png.asset.json"]?.url ?? "", opticalWidth: 120.9, opticalRatio: "232 / 112" },
  { name: "Storadis", src: clientPointers["../assets/clients/client-supplied-28.png.asset.json"]?.url ?? "", opticalWidth: 167.1, opticalRatio: "380 / 96" },
  { name: "Talent Solutions", src: clientPointers["../assets/clients/client-supplied-30.png.asset.json"]?.url ?? "", opticalWidth: 80.2, opticalRatio: "376 / 188" },
  { name: "Adonea", src: clientPointers["../assets/clients/client-supplied-31.png.asset.json"]?.url ?? "", opticalWidth: 170.0, opticalRatio: "380 / 84" },
  { name: "WindowGlass", src: clientPointers["../assets/clients/client-supplied-32.png.asset.json"]?.url ?? "", opticalWidth: 101.3, opticalRatio: "168 / 112" },
  { name: "X-BIONIC", src: clientPointers["../assets/clients/client-supplied-33.png.asset.json"]?.url ?? "", opticalWidth: 170.0, opticalRatio: "380 / 54" },
  { name: "Žiža", src: clientPointers["../assets/clients/client-supplied-34.png.asset.json"]?.url ?? "", opticalWidth: 154.3, opticalRatio: "378 / 112" },
];

// Background photos for industry cards (keyed by industry number) and the solution selector's
// dark detail panel (keyed by solution slug).
const industryPointers = import.meta.glob<{ url: string }>("../assets/industries/*.asset.json", { eager: true, import: "default" });
const solutionPointers = import.meta.glob<{ url: string }>("../assets/solutions/*.asset.json", { eager: true, import: "default" });

const industryFiles: Record<string, string> = { "01": "fotovoltika", "02": "pergoly", "03": "eshopy", "04": "salony", "05": "b2b", "06": "nabor" };
const solutionFiles: Record<string, string> = {
  "viac-predajov-z-eshopu": "eshop",
  "viac-dopytov": "dopyty",
  "prva-strana-na-googli": "google",
  "silna-znacka": "znacka",
  "novy-web-alebo-eshop": "web",
  "firma-s-ai": "ai",
};

export function industryPhoto(n: string): string {
  const file = industryFiles[n];
  return file ? industryPointers[`../assets/industries/industry-${file}.webp.asset.json`]?.url ?? "" : "";
}

export function solutionPhoto(slug: string): { src: string; width: number; height: number } | null {
  const file = solutionFiles[slug];
  const src = file ? solutionPointers[`../assets/solutions/solution-photo-${file}.webp.asset.json`]?.url ?? "" : "";
  return src ? { src, width: 1536, height: 1024 } : null;
}
