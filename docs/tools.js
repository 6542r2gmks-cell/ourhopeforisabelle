const tools = document.querySelector('.tools');
if (tools) {
  const status = document.createElement('span');
  status.setAttribute('role','status');
  function button(label, action, target) {
    const b = document.createElement('button');
    b.textContent = label;
    b.onclick = action;
    target.append(b);
  }
  button('Print or save PDF', () => window.print(), tools);
  tools.append(status);
  for (const quote of document.querySelectorAll('article:not(.book) > blockquote')) {
    const row = document.createElement('div');
    row.className = 'tools copy';
    const feedback = status.cloneNode();
    button('Copy text', async () => {
      try {
        await navigator.clipboard.writeText(quote.innerText);
        feedback.textContent = 'Copied';
      } catch {
        const selection = window.getSelection();
        selection.selectAllChildren(quote);
        feedback.textContent = 'Text selected. Choose Copy.';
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
