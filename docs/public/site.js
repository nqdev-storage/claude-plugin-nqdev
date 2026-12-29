// Dùng chung cho docs/public và docs/team. Nạp trong <head>, trước khi vẽ trang để không nháy sai màu.
(function () {
  var root = document.documentElement;
  var saved;
  try { saved = localStorage.getItem('docs-theme'); } catch (e) {}
  root.dataset.theme = saved || 'light';

  document.addEventListener('DOMContentLoaded', function () {
    var button = document.getElementById('theme-toggle');
    function label() { button.textContent = root.dataset.theme === 'dark' ? 'Chế độ sáng' : 'Chế độ tối'; }
    button.addEventListener('click', function () {
      root.dataset.theme = root.dataset.theme === 'dark' ? 'light' : 'dark';
      try { localStorage.setItem('docs-theme', root.dataset.theme); } catch (e) {}
      label();
    });
    label();
  });

  // Bấm lại link của mục đang có trong URL thì hash không đổi, Docsify không cuộn; tự cuộn.
  document.addEventListener('click', function (event) {
    var link = event.target.closest('a[href*="?id="]');
    if (!link || decodeURIComponent(link.hash) !== decodeURIComponent(location.hash)) return;
    var target = document.getElementById(new URLSearchParams(link.hash.split('?')[1]).get('id'));
    if (target) target.scrollIntoView();
  });

  function wrap(className, nodes) {
    var box = document.createElement('section');
    box.className = className;
    nodes[0].before(box);
    box.append.apply(box, nodes);
    return box;
  }

  function cards(hook) {
    hook.doneEach(function () {
      var main = document.querySelector('.markdown-section');
      main.querySelectorAll('p > strong:first-child').forEach(function (label) {
        var p = label.parentNode;
        if (label.textContent === 'Nên cài gì trước:') p.className = 'start';
        if (label.textContent === 'Lưu ý:') {
          var list = p.nextElementSibling;
          wrap('note', list && list.tagName === 'UL' ? [p, list] : [p]);
        }
      });
      main.querySelectorAll('table').forEach(function (table) { wrap('scroll', [table]); });
      main.querySelectorAll('h2').forEach(function (h2) {
        var nodes = [h2];
        for (var n = h2.nextElementSibling; n && n.tagName !== 'H2'; n = n.nextElementSibling) nodes.push(n);
        wrap('card', nodes);
      });
      // Bảng nằm trước h2 đầu tiên thì có card riêng.
      main.querySelectorAll(':scope > .scroll').forEach(function (box) { wrap('card', [box]); });
    });
    // Docsify cuộn tới mục trong URL trước khi font tải xong nên lệch; cuộn lại sau animation 500ms của nó.
    hook.ready(function () {
      var id = new URLSearchParams(location.hash.split('?')[1]).get('id');
      if (!id) return;
      setTimeout(function () {
        document.fonts.ready.then(function () {
          var target = document.getElementById(id);
          if (target) target.scrollIntoView();
        });
      }, 600);
    });
  }

  function copyCode(hook) {
    hook.doneEach(function () {
      if (!navigator.clipboard) return;
      document.querySelectorAll('.markdown-section pre').forEach(function (pre) {
        var button = document.createElement('button');
        button.type = 'button';
        button.className = 'copy-code';
        button.textContent = 'Copy';
        button.setAttribute('aria-live', 'polite');
        button.addEventListener('click', function () {
          function show(text) {
            button.textContent = text;
            setTimeout(function () { button.textContent = 'Copy'; }, 1500);
          }
          navigator.clipboard.writeText(pre.querySelector('code').textContent)
            .then(function () { show('Đã copy'); }, function () { show('Không copy được'); });
        });
        pre.appendChild(button);
      });
    });
  }

  // Chạy sau cards(), nếu không chân trang sẽ bị gom vào card cuối.
  function author(hook) {
    hook.doneEach(function () {
      document.querySelector('.markdown-section').insertAdjacentHTML('beforeend',
        '<footer class="author">Tác giả: Nguyễn Quý · <a href="https://blogs.nhquydev.net/">blogs.nhquydev.net</a></footer>');
    });
  }

  window.sitePlugins = [cards, copyCode, author];
})();
