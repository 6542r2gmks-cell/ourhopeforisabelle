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
  for (const quote of document.querySelectorAll('article:not(.book) blockquote')) {
    const row = document.createElement('div');
    row.className = 'tools copy';
    const feedback = status.cloneNode();
    button('Copy words', async () => {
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
