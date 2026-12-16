const slides = document.querySelectorAll('.slide');
const thumbs = document.querySelectorAll('.thumb');
const form = document.querySelector('form');
const dialog = document.querySelector('dialog');
const fields = form.elements;
const output = form.querySelector('output');

if (slides.length > 1) {
  let index = 0;
  function show(n) {
    index = (n + slides.length) % slides.length;
    slides.forEach((slide, i) => {
      slide.hidden = i !== index;
      const title = slide.querySelector('.title');
      const heading = document.createElement(slide.hidden ? 'div' : 'h1');
      heading.className = 'title';
      heading.textContent = title.textContent;
      title.replaceWith(heading);
      thumbs[i].setAttribute('aria-pressed', i === index);
    });
    fields.game.selectedIndex = index;
    output.value = '';
    document.querySelector('#count').textContent = '0' + (index + 1);
    document.querySelector('.track').style.setProperty('--progress', (index + 1) / slides.length);
  }
  thumbs.forEach((button, i) => button.onclick = () => show(i));
  document.querySelector('#prev').onclick = () => show(index - 1);
  document.querySelector('#next').onclick = () => show(index + 1);
  const hero = document.querySelector('.hero');
  let start;
  hero.ontouchstart = e => start = e.touches[0].clientX;
  hero.ontouchend = e => {
    const dx = start - e.changedTouches[0].clientX;
    if (Math.abs(dx) > 60) show(index + Math.sign(dx));
  };
}
document.querySelectorAll('.check').forEach(button => {
  button.onclick = () => dialog.showModal();
});
document.querySelector('#close').onclick = () => dialog.close();
form.oninput = () => output.value = '';
form.onsubmit = event => {
  event.preventDefault();
  const [min, recommended, disk] = limits[fields.game.value];
  const ram = fields.ram.valueAsNumber;
  const missing = [];
  if (ram < min) missing.push('оперативной памяти нужно минимум ' + min + ' ГБ');
  if (fields.disk.valueAsNumber < disk) missing.push('освободите на диске место до ' + disk + ' ГБ');
  output.value = missing.length ? 'Для запуска ' + missing.join(', ') + '.' :
    'По памяти и месту на диске ПК соответствует ' +
    (ram >= recommended ? 'рекомендуемым' : 'минимальным') +
    ' требованиям. Сверьте также процессор, видеокарту и ОС.';
};

const demo = document.querySelector('.demo');
if (demo) {
  const play = document.querySelector('.play');
  const choices = demo.querySelector('.choices');
  const result = demo.querySelector('output');
  const again = demo.querySelector('.again');
  play.onclick = () => {
    play.hidden = true;
    demo.hidden = false;
    choices.firstElementChild.focus();
  };
  [...choices.children].forEach((choice, index) => {
    choice.onclick = () => {
      const won = index === Number(demo.dataset.answer);
      result.value = won ? demo.dataset.success : demo.dataset.hint;
      if (won) {
        choices.hidden = true;
        again.hidden = false;
        again.focus();
      }
    };
  });
  again.onclick = () => {
    result.value = '';
    choices.hidden = false;
    again.hidden = true;
    choices.firstElementChild.focus();
  };
}
