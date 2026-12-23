const { test } = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');

function bootMenu() {
  const listeners = { document: {}, toggle: {}, menu: {}, breakpoint: {} };
  const attributes = { 'aria-expanded': 'false' };
  const label = { textContent: 'Menu' };
  const toggle = {
    setAttribute(name, value) { attributes[name] = value; },
    getAttribute(name) { return attributes[name]; },
    addEventListener(name, callback) { listeners.toggle[name] = callback; },
    querySelector() { return label; },
    focus() { toggle.focused = true; },
  };
  const menu = {
    dataset: { open: 'false' }, hidden: true,
    addEventListener(name, callback) { listeners.menu[name] = callback; },
  };
  const breakpoint = { addEventListener(name, callback) { listeners.breakpoint[name] = callback; } };
  const document = {
    querySelector(selector) {
      if (selector === '.menu-toggle') return toggle;
      if (selector === '#mobile-navigation') return menu;
      throw new Error(`Unexpected selector: ${selector}`);
    },
    addEventListener(name, callback) { listeners.document[name] = callback; },
  };
  const source = fs.readFileSync('index.html', 'utf8').split('<script>', 2)[1].split('</script>', 1)[0];
  vm.runInNewContext(source, { document, window: { matchMedia: () => breakpoint } });
  return { listeners, attributes, label, toggle, menu };
}

function eventTarget(selectorResult) {
  return { closest: (selector) => selectorResult[selector] || null };
}

test('botão alterna menu e sincroniza rótulos, estado ARIA e hidden', () => {
  const { listeners, attributes, label, menu } = bootMenu();
  listeners.toggle.click();
  assert.equal(attributes['aria-expanded'], 'true');
  assert.equal(menu.hidden, false);
  assert.equal(menu.dataset.open, 'true');
  assert.equal(label.textContent, 'Fechar');
  listeners.toggle.click();
  assert.equal(attributes['aria-expanded'], 'false');
  assert.equal(menu.hidden, true);
  assert.equal(label.textContent, 'Menu');
});

test('Escape fecha menu aberto e devolve foco ao botão', () => {
  const { listeners, toggle, attributes, menu } = bootMenu();
  listeners.toggle.click();
  listeners.document.keydown({ key: 'Escape' });
  assert.equal(attributes['aria-expanded'], 'false');
  assert.equal(menu.hidden, true);
  assert.equal(toggle.focused, true);
});

test('clique fora fecha; seleção de link fecha sem ação falsa', () => {
  const { listeners, attributes, menu } = bootMenu();
  listeners.toggle.click();
  listeners.document.click({ target: eventTarget({ '.site-header': null }) });
  assert.equal(attributes['aria-expanded'], 'false');
  listeners.toggle.click();
  listeners.menu.click({ target: eventTarget({ a: {} }) });
  assert.equal(attributes['aria-expanded'], 'false');
  assert.equal(menu.hidden, true);
});

test('mudança para desktop fecha o menu móvel', () => {
  const { listeners, attributes, menu } = bootMenu();
  listeners.toggle.click();
  listeners.breakpoint.change({ matches: false });
  assert.equal(attributes['aria-expanded'], 'false');
  assert.equal(menu.hidden, true);
});
