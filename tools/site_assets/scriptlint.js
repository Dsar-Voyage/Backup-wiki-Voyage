/* Script helpers shared by the World checker, the script checker and the trigger builder. They read code;
   they never run it. */
(() => {
  'use strict';
  // Finds `return` statements that are not inside any function. Comments and string literals are
  // removed first. A heuristic: it reads the code, it does not run it.
  // Blanks comments, strings, template text and regex literals, keeping newlines so line numbers hold.
  function codeOnly(source) {
    let out = '';
    let i = 0;
    let last = '';  // last significant character outside literals
    let lastWord = '';
    const n = source.length;
    const blank = text => text.replace(/[^\n]/g, ' ');
    while (i < n) {
      const ch = source[i];
      const next = source[i + 1];
      if (ch === '/' && next === '/') {
        let j = source.indexOf('\n', i);
        if (j < 0) j = n;
        out += blank(source.slice(i, j));
        i = j;
      } else if (ch === '/' && next === '*') {
        let j = source.indexOf('*/', i + 2);
        j = j < 0 ? n : j + 2;
        out += blank(source.slice(i, j));
        i = j;
      } else if (ch === '"' || ch === "'" || ch === '`') {
        let j = i + 1;
        while (j < n && source[j] !== ch) {
          if (source[j] === '\\') j += 1;
          else if (ch !== '`' && source[j] === '\n') break;
          j += 1;
        }
        j = Math.min(n, j + 1);
        out += '""' + blank(source.slice(i + 2, j));
        i = j;
        last = '"';
      } else if (ch === '/' && (last === '' || /[(,=:[!&|?{};+\-*%~^<>]/.test(last) || /^(return|typeof|case|do|else|in|of|void|yield|await)$/.test(lastWord))) {
        let j = i + 1;
        let inClass = false;
        while (j < n && source[j] !== '\n') {
          const c = source[j];
          if (c === '\\') j += 1;
          else if (c === '[') inClass = true;
          else if (c === ']') inClass = false;
          else if (c === '/' && !inClass) break;
          j += 1;
        }
        j += 1;
        while (j < n && /[a-z]/i.test(source[j])) j += 1;
        out += '/r/' + blank(source.slice(i + 3, j));
        i = j;
        last = '/';
        lastWord = '';
      } else {
        out += ch;
        if (/\S/.test(ch)) {
          last = ch;
          if (/[\w$]/.test(ch)) {
            let k = i;
            while (k > 0 && /[\w$]/.test(source[k - 1])) k -= 1;
            lastWord = source.slice(k, i + 1);
          } else {
            lastWord = '';
          }
        }
        i += 1;
      }
    }
    return out;
  }

  function strayReturns(source) {
    const text = codeOnly(source);
    const stack = [];
    const found = [];
    const blockWords = /\b(if|for|while|switch|catch|with)\s*$/;
    for (let i = 0; i < text.length; i += 1) {
      const ch = text[i];
      if (ch === '{') {
        const before = text.slice(Math.max(0, i - 400), i).replace(/\s+$/, '');
        let kind = 'block';
        if (/=>$/.test(before)) kind = 'function';
        else if (/\)$/.test(before)) {
          let depth = 0;
          let j = before.length - 1;
          for (; j >= 0; j -= 1) {
            if (before[j] === ')') depth += 1;
            else if (before[j] === '(') { depth -= 1; if (depth === 0) break; }
          }
          const head = before.slice(0, Math.max(0, j)).replace(/\s+$/, '');
          kind = blockWords.test(head) ? 'block' : 'function';
        } else if (/\bclass\b[^{;]*$/.test(before)) kind = 'function';
        stack.push(kind);
      } else if (ch === '}') {
        stack.pop();
      } else if (ch === 'r' && text.startsWith('return', i) && !/[\w$.]/.test(text[i - 1] || '') && !/[\w$]/.test(text[i + 6] || '')) {
        if (!stack.includes('function')) {
          found.push(text.slice(0, i).split('\n').length);
        }
      }
    }
    return found;
  }

  window.VoyageScriptLint = {codeOnly, strayReturns};
})();
