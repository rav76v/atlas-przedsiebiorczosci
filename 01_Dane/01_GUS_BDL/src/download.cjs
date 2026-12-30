// Skrypt automatyzuje pobieranie danych z Banku Danych Lokalnych GUS.
//
// Wykorzystuje bibliotekę Playwright do sterowania przeglądarką
// Chromium i wykonywania czynności, które podczas ręcznego
// pobierania danych musielibyśmy wykonać samodzielnie.
//
// Na podstawie konfiguracji zapisanej w sources.json otwiera
// odpowiednie strony BDL, zaznacza dostępne lata, stosuje filtry,
// wybiera jednostki terytorialne i pobiera dane w formacie CSV
// spakowane do archiwów ZIP.
//
// Skrypt został napisany w JavaScript i jest uruchamiany
// w środowisku Node.js.

const { chromium } = require('playwright');
const fs = require('node:fs/promises');
const path = require('node:path');
const specs = require('./sources.json');

async function settled(page) {
  await page.waitForFunction(() => window.Sys?.WebForms &&
    !Sys.WebForms.PageRequestManager.getInstance().get_isInAsyncPostBack());
}

async function download(browser, folder, subject, { route, filters }) {
  const page = await browser.newPage();
  page.setDefaultTimeout(75000);
  const widget = id => page.locator('#ctl00_ContentPlaceHolder_' + id);
  try {
    await page.goto('https://bdl.stat.gov.pl/bdl/dane/podgrup/wymiary/' + route);
    const cookie = page.getByText('Zrozumiałem, zamknij ten komunikat');
    if (await cookie.isVisible()) await cookie.click();
    await settled(page);
    const metadata = (await page.locator('body').innerText()).match(/Ostatnia aktualizacja\s+(\d\d\.\d\d\.\d{4})/);
    await widget('lata_SelectAll').click();
    for (const [i, filter] of filters.entries()) {
      const dim = 'wym' + (i + 1);
      const list = widget(dim + '_ElementsList');
      await list.locator('li').first().waitFor();
      await settled(page);
      if (filter === '*') await widget(dim + '_SelectAll').click();
      else await list.getByText(filter, { exact: true }).click();
    }
    await page.locator('[id$="_dalej1"]:not(.rbDisabled)').click();
    await page.locator('button.rlbTransferAllFrom').click();
    await page.locator('[id$="_dalej1"]:not(.rbDisabled)').click();
    const button = label => page.locator('.rtbText').filter({ hasText: new RegExp('^' + label + '$') });
    await button('Kod').waitFor({ timeout: 180000 });
    // Kreator zapamiętuje wybór kolumny „Kod” w danej sesji. Każdą podgrupę
    // otwieram w osobnej sesji i włączam tę kolumnę, żeby móc łączyć dane po kodach.
    await button('Kod').click();
    await settled(page);
    await button('Export').click();
    const [file] = await Promise.all([
      page.waitForEvent('download', { timeout: 240000 }),
      page.getByText('CSV – tablica relacyjna (zip)', { exact: true }).click()
    ]);
    const name = file.suggestedFilename();
    if (!new RegExp('^[A-Z]+_' + subject + '_CREL_[0-9]{14}\\.zip$').test(name)) throw Error('Nieoczekiwana nazwa archiwum ' + name);
    const target = path.join(folder, name);
    const temporary = target + '.partial';
    await file.saveAs(temporary);
    if (await file.failure()) throw Error('Nie udało się pobrać całego pliku ' + name);
    await fs.link(temporary, target);
    await fs.unlink(temporary);
    console.log(subject, name, 'data aktualizacji', metadata?.[1]);
  } finally { await page.context().close(); }
}

async function main() {
  const [folder, ...requested] = process.argv.slice(2);
  if (!folder) throw Error('Użycie: node download.cjs KATALOG_ZIP [PODGRUPA ...]');
  await fs.mkdir(folder, {recursive:true});
  const browser = await chromium.launch({executablePath:process.env.CHROME_BIN || undefined});
  let failures = 0;
  try {
    for (const id of requested.length ? requested : Object.keys(specs)) {
      if ((await fs.readdir(folder)).some(name => new RegExp('^[A-Z]+_' + id + '_CREL_\\d{14}\\.zip$').test(name))) continue;
      try { await download(browser, folder, id, specs[id]); }
      catch (error) { console.error(id, error.message); failures++; }
    }
  } finally { await browser.close(); }
  process.exitCode = Number(failures > 0);
}
main().catch(error => { console.error(error); process.exitCode = 1; });
