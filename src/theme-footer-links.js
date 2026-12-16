(function () {
  /* runs last on the page, so the header, the page and the footer are all there */
  var path = location.pathname, here = function (id) { return document.getElementById(id); };
  var links = document.querySelectorAll('#phx-hd a, #phx-ft a');
  links.forEach(function (a) {
    var h = a.getAttribute('href') || '';
    // on the homepage, keep section links on the page (no reload) and send the name back to the top
    if (path === '/' && h.indexOf('/#') === 0 && here(h.slice(2))) a.setAttribute('href', h.slice(1));
    if (path === '/' && h === '/' && here('phx')) { a.setAttribute('href', '#phx'); if (a.closest('#phx-ft') && a.getAttribute('aria-label')) a.setAttribute('aria-label', 'The Phoenix Inn, back to top'); }
    // on the booking page, Book a table jumps to the form and Find us to the directions
    if (path === '/reservations/' && h === '/reservations/' && here('phx-book')) a.setAttribute('href', '#phx-book');
    if (path === '/reservations/' && h === '#phx-find' && here('phx-directions') && a.closest('#phx-hd')) a.setAttribute('href', '#phx-directions');
    // mark the footer link for the page you are on
    if (a.closest('#phx-ft .phx-footlinks') && h === path && h !== '/') a.setAttribute('aria-current', 'page');
  });
  var yr = document.querySelector('#phx-ft .phx-year'); if (yr) yr.textContent = new Date().getFullYear();
})();
