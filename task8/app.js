const find = selector => document.querySelector(selector);
const menu = find('.burger');
function toggleMenu(open) {
  menu.setAttribute('aria-expanded', open);
  find('header').classList.toggle('open', open);
  if (open) find('nav a').focus();
}
menu.onclick = () => toggleMenu(menu.getAttribute('aria-expanded') !== 'true');
find('nav').onclick = () => toggleMenu(false);
document.addEventListener('keydown', event => {
  if (event.key === 'Escape' && find('header.open')) {
    toggleMenu(false);
    menu.focus();
  }
});

const modal = find('dialog');
const form = find('form');
const phone = form.querySelector('[type=tel]');
const statusText = modal.querySelector('[role=status]');
document.querySelectorAll('[data-call]').forEach(button => {
  button.onclick = () => {
    toggleMenu(false);
    form.hidden = false;
    statusText.textContent = '';
    find('#choice').textContent = button.dataset.call;
    modal.showModal();
    form.querySelector('input').focus();
  };
});
find('.close').onclick = () => modal.close();
modal.onclose = () => {
  form.reset();
  phone.setCustomValidity('');
};
phone.oninput = () => {
  const clean = phone.value.replace(/[()\s-]/g, '');
  phone.setCustomValidity(/^(?:\+?7|8)?\d{10}$/.test(clean) ? '' : 'Введите номер, например +7 999 123-45-67');
};
form.onsubmit = event => {
  event.preventDefault();
  form.hidden = true;
  statusText.textContent = 'Форма заполнена верно. Это учебный сайт, заявка не отправлена.';
  find('.close').focus();
};

const hero = find('.hero');
if (hero) {
  const slides = hero.querySelectorAll('.slide');
  const thumbs = hero.querySelectorAll('.thumbs button');
  let current = 0;
  function show(index) {
    current = (index + slides.length) % slides.length;
    slides.forEach((slide, i) => {
      slide.setAttribute('aria-hidden', i !== current);
      thumbs[i].setAttribute('aria-pressed', i === current);
    });
    find('.counter b').textContent = String(current + 1).padStart(2, '0');
    find('.counter span').style.setProperty('--progress', (current + 1) / slides.length);
  }
  thumbs.forEach((thumb, i) => thumb.onclick = () => show(i));
  find('.next').onclick = () => show(current + 1);
  find('.prev').onclick = () => show(current - 1);
  hero.onkeydown = event => {
    if (event.key === 'ArrowRight') show(current + 1);
    if (event.key === 'ArrowLeft') show(current - 1);
  };
  let start;
  hero.ontouchstart = event => start = event.touches[0];
  hero.ontouchend = event => {
    const end = event.changedTouches[0];
    const dx = end.clientX - start.clientX;
    if (Math.abs(dx) > Math.max(50, Math.abs(end.clientY - start.clientY))) show(current - Math.sign(dx));
  };
}

