// Small extras. Every page can be read without this file.

// Phone menu
const menuButton = document.querySelector('.menu-button');
menuButton.addEventListener('click', () => {
  const open = menuButton.getAttribute('aria-expanded') !== 'true';
  menuButton.setAttribute('aria-expanded', open);
  menuButton.textContent = open ? 'Close' : 'Menu';
});
document.getElementById('menu').addEventListener('click', (event) => {
  if (event.target.closest('a') && menuButton.getAttribute('aria-expanded') === 'true') menuButton.click();
});

// Home page: weeks fold up on a phone and always show in full on a wide screen
const weeks = document.querySelectorAll('.week');
const phone = matchMedia('(max-width: 700px)');
function foldWeeks() {
  weeks.forEach((week, i) => {
    week.open = !phone.matches || i === 0;
    week.firstElementChild.tabIndex = phone.matches ? 0 : -1;
  });
}
foldWeeks();
phone.addEventListener('change', foldWeeks);

// Line up columns of numbers on the right
document.querySelectorAll('.part table').forEach((table) => {
  const rows = [...table.tBodies[0].rows];
  for (let i = 1; i < table.rows[0].cells.length; i++) {
    const cells = rows.map((row) => row.cells[i].textContent.trim()).filter(Boolean);
    if (cells.length && cells.every((text) => /^[−+-]?\$?[\d,.]+%?$/.test(text))) {
      [...table.rows].forEach((row) => row.cells[i].classList.add('number'));
    }
  }
});
