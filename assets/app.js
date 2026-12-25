/* Lirhanda Girls High School: menu, filters and contact form. */
(function () {
  'use strict';

  /* Mobile menu */
  var btn = document.getElementById('menuBtn');
  var nav = document.getElementById('nav');
  if (btn && nav) {
    var label = btn.querySelector('.label');
    var setOpen = function (open) {
      nav.classList.toggle('open', open);
      btn.setAttribute('aria-expanded', open ? 'true' : 'false');
      if (label) label.textContent = open ? 'Close' : 'Menu';
    };
    btn.addEventListener('click', function () { setOpen(!nav.classList.contains('open')); });
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && nav.classList.contains('open')) { setOpen(false); btn.focus(); }
    });
    document.addEventListener('click', function (e) {
      if (nav.classList.contains('open') && !nav.contains(e.target) && !btn.contains(e.target)) setOpen(false);
    });
  }

  /* Filter chips on the staff and student pages */
  document.querySelectorAll('[data-filter-group]').forEach(function (group) {
    var list = document.getElementById(group.getAttribute('data-target'));
    var count = document.getElementById(group.getAttribute('data-count'));
    if (!list) return;
    var items = Array.prototype.slice.call(list.children);
    var LIMIT = 8, expanded = false, current = 'all';
    var more = document.createElement('button');
    more.type = 'button'; more.className = 'btn btn-line showmore';
    list.parentNode.appendChild(more);
    var apply = function (key) {
      current = key;
      var matches = 0, shown = 0;
      group.querySelectorAll('button[data-filter]').forEach(function (b) {
        b.setAttribute('aria-pressed', b.getAttribute('data-filter') === key ? 'true' : 'false');
      });
      items.forEach(function (item) {
        var match = key === 'all' || item.getAttribute('data-group') === key;
        if (match) matches += 1;
        var show = match && (expanded || matches <= LIMIT);
        item.hidden = !show;
        if (show) shown += 1;
      });
      if (count) count.textContent = 'Showing ' + shown + ' of ' + matches;
      more.hidden = matches <= LIMIT;
      more.textContent = expanded ? 'Show fewer' : 'Show all ' + matches;
    };
    more.addEventListener('click', function () { expanded = !expanded; apply(current); });
    apply('all');
    group.addEventListener('click', function (e) {
      var b = e.target.closest('button[data-filter]');
      if (b) apply(b.getAttribute('data-filter'));
    });
    var hash = (location.hash || '').replace('#', '');
    if (hash && group.querySelector('button[data-filter="' + hash + '"]')) apply(hash);
  });

  /* Contact form: opens the visitor's email app with the message filled in */
  var form = document.getElementById('contactForm');
  if (form) {
    var note = document.getElementById('formNote');
    var show = function (kind, text) { note.hidden = false; note.className = 'form-note ' + kind; note.textContent = text; };
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var name = form.elements.name.value.trim();
      var email = form.elements.email.value.trim();
      var topic = form.elements.topic.value;
      var msg = form.elements.message.value.trim();
      if (!name || !email || !msg) { show('err', 'Please fill in your name, email address and message.'); return; }
      var to = form.getAttribute('data-to');
      var subject = (topic || 'Website enquiry') + ' from ' + name;
      var body = msg + '\n\nFrom: ' + name + ' (' + email + ')';
      show('ok', 'Your email app should open with the message ready to send. If it does not, write to ' + to + '.');
      window.location.href = 'mailto:' + to + '?subject=' + encodeURIComponent(subject) + '&body=' + encodeURIComponent(body);
    });
  }

  /* Footer year */
  var yr = document.getElementById('year');
  if (yr) yr.textContent = String(new Date().getFullYear());
})();
