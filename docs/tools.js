const tools = document.querySelector('[data-print]');
{
  const status = document.createElement('span');
  status.setAttribute('role','status');
  function button(label, action, target) {
    const b = document.createElement('button');
    b.textContent = label;
    b.onclick = action;
    target.append(b);
  }
  if (tools) button(tools.dataset.print, () => window.print(), tools);
  for (const quote of document.querySelectorAll(':is(.what-to-say,.work,.alongside) > blockquote')) {
    const row = document.createElement('div');
    row.className = 'tools copy';
    const feedback = status.cloneNode();
    button(document.documentElement.lang==='es'?'Copiar mensaje':'Copy message', async () => {
      try {
        await navigator.clipboard.writeText(quote.lastChild.textContent.trim());
        feedback.textContent = document.documentElement.lang==='es'?'Copiado':'Copied';
      } catch {
        const selection = window.getSelection();
        selection.selectAllChildren(quote.lastChild);
        feedback.textContent = document.documentElement.lang==='es'?'Texto seleccionado. Elige Copiar.':'Text selected. Choose Copy.';
      }
    }, row);
    row.append(feedback);
    quote.after(row);
  }
}
const field = document.querySelector('#q');
if (field) {
  field.parentElement.hidden = false;
  const entries = [...document.querySelectorAll('.entry')];
  function filter() {
    const terms = field.value.trim().toLowerCase().replace(/[-–]/g,' ').split(/\s+/);
    document.querySelector('.topics').hidden = field.value.trim().length > 0;
    let matches = 0;
    for (const item of entries) {
      const haystack = (item.textContent + ' ' + item.dataset.terms).toLowerCase().replace(/[-–]/g,' ');
      item.hidden = !terms.every(t => haystack.includes(t));
      if (!item.hidden) matches++;
    }
    for (const group of document.querySelectorAll('.group')) {
      group.hidden = !group.querySelector('.entry:not([hidden])');
    }
    document.querySelector('#results').textContent = matches ? matches + (matches === 1 ? ' guide' : ' guides') : 'No matches. Try a shorter phrase or clear the search to browse all guides.';
  }
  field.addEventListener('input',filter);
  filter();
}
for (const area of document.querySelectorAll('.sheet textarea')) {
  const update = () => { area.nextElementSibling.textContent = area.value; };
  area.addEventListener('input',update);
  window.addEventListener('beforeprint',update);
  update();
}

// The worksheet never sends or stores entries, even during a language switch.
const alternate = document.querySelector('#other-language');
if (alternate) document.addEventListener('click', event => {
  const link = event.target.closest('a[hreflang],.worksheet a[lang]');
  if (!link || event.button || event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
  event.preventDefault();
  const root = document.documentElement;
  const next = alternate.content;
  const slots = next.querySelectorAll('[data-slot]');
  const fields = document.querySelectorAll('.sheet textarea');
  if (fields.length !== slots.length) return;
  history.replaceState(null,'',link.href);
  root.lang = link.lang;
  const oldTitle = document.title;
  document.title = alternate.dataset.title;
  alternate.dataset.title = oldTitle;
  document.querySelector('link[rel=canonical]').href = location.href;
  const previous = document.createDocumentFragment();
  alternate.remove();
  while (document.body.firstChild) previous.append(document.body.firstChild);
  fields.forEach((area,i) => {
    const blank = document.createElement('span');
    blank.dataset.slot = '';
    area.replaceWith(blank);
    slots[i].replaceWith(area);
    area.dispatchEvent(new Event('input'));
    blank.nextElementSibling.textContent = '';
  });
  document.body.append(next,alternate);
  next.append(previous);
  const row = document.querySelector('[data-print]');
  if (!row.firstElementChild) {
    const button = document.createElement('button');
    button.textContent = row.dataset.print;
    button.onclick = () => window.print();
    row.append(button);
  }
  document.querySelector('.language').focus({preventScroll:true});
});
