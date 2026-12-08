// render-math.js -- typeset GitHub-syntax mathematics with KaTeX on the GitHub Pages site.
// The Markdown pages write inline math as $`...`$ and display math as ```math blocks, the syntax
// github.com renders natively. On Pages, kramdown turns them into $<code>...</code>$ and a code
// block with the class language-math; this script replaces each with typeset mathematics.
// A formula KaTeX cannot parse is shown as its source, in red, rather than dropped.
(function () {
  function render() {
    if (!window.katex) { return; }
    var opts = { throwOnError: false, strict: 'ignore' };

    // Display math: <div class="language-math highlighter-rouge">...<code>tex</code>...</div>
    // (kramdown with Rouge), or <pre><code class="language-math">tex</code></pre>.
    var blocks = document.querySelectorAll('div.language-math, pre > code.language-math');
    Array.prototype.forEach.call(blocks, function (el) {
      var code = el.tagName === 'CODE' ? el : (el.querySelector('code') || el);
      var box = el.tagName === 'CODE' ? el.parentElement : el;
      var out = document.createElement('div');
      out.className = 'math-display';
      katex.render(code.textContent.replace(/\n$/, ''), out, Object.assign({ displayMode: true }, opts));
      box.parentNode.replaceChild(out, box);
    });

    // Inline math: a code element with a text node ending in "$" before it and one starting
    // with "$" after it.
    var codes = Array.prototype.slice.call(document.querySelectorAll('code'));
    codes.forEach(function (c) {
      if (c.closest('pre')) { return; }
      var prev = c.previousSibling, next = c.nextSibling;
      if (!prev || !next || prev.nodeType !== 3 || next.nodeType !== 3) { return; }
      if (prev.nodeValue.slice(-1) !== '$' || next.nodeValue.charAt(0) !== '$') { return; }
      var span = document.createElement('span');
      span.className = 'math-inline';
      katex.render(c.textContent, span, Object.assign({ displayMode: false }, opts));
      prev.nodeValue = prev.nodeValue.slice(0, -1);
      next.nodeValue = next.nodeValue.slice(1);
      c.parentNode.replaceChild(span, c);
    });
  }
  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', render);
  } else {
    render();
  }
})();
