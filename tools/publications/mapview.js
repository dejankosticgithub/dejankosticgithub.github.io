/* 3D passage map viewer, shared by publications.html and the homepage. */
function DKMapView(root, M, O) {
  // O: papers [{id,t,v,y,ar}], areas [[id,label]], colors {light,dark}, dark, tjs, emb,
  //    goTo(id), area() / toggleArea(id) (optional: otherwise the legend isolates areas on the map),
  //    visible() -> {paperIndex:1} (optional), fallback(q, statusEl), capNote
    var $ = function (s) { return root.querySelector(s); };
    var esc = function (s) { return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; }); };
    var PUBS = O.papers, AREA = {}; O.areas.forEach(function (a) { AREA[a[0]] = a[1]; });
    var localArea = null;
    var areaSel = O.area || function () { return localArea; };
    var sec = $('#dp-map'), stage = $('#dp-stage'), cv = $('#dp-canvas'), ctx = cv.getContext('2d'), tip = $('#dp-tip');
    sec.hidden = false;
    var idx = {}; PUBS.forEach(function (p, i) { idx[p.id] = i; });
    var AREAS = O.areas.map(function (a) { return a[0]; });
    var N = M.pid.length, X = new Float32Array(N), Y = new Float32Array(N), Z = new Float32Array(N);
    var PAP = new Int16Array(N), COL = new Uint8Array(N);
    for (var i = 0; i < N; i++) {
      X[i] = M.xyz[i][0]; Y[i] = M.xyz[i][1]; Z[i] = M.xyz[i][2];
      PAP[i] = idx[M.pid[i]]; COL[i] = AREAS.indexOf(PUBS[PAP[i]].ar);
    }
    var mqDark = window.matchMedia ? matchMedia('(prefers-color-scheme: dark)') : null;
    function pal() { return (O.dark && mqDark && mqDark.matches) ? O.colors.dark : O.colors.light; }
    var reduce = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
    var V = { yaw: 0.7, pitch: -0.3, zoom: 1 }, T = null;          // view + animation target
    var spin = !reduce, drag = null, hoverI = -1, hoverP = -1, hits = null, live = {}, needs = true, onscreen = true;
    var SX = new Float32Array(N), SY = new Float32Array(N), DEP = new Float32Array(N), RAD = new Float32Array(N), ACT = new Uint8Array(N);
    var order = new Uint32Array(N); for (i = 0; i < N; i++) order[i] = i;
    var W = 0, H = 0, dpr = 1;
    function size() {
      var r = stage.getBoundingClientRect(); dpr = Math.min(window.devicePixelRatio || 1, 2);
      W = r.width; H = r.height; cv.width = Math.round(W * dpr); cv.height = Math.round(H * dpr); needs = true;
    }
    size();
    if (window.ResizeObserver) new ResizeObserver(size).observe(stage); else window.addEventListener('resize', size);
    if (window.IntersectionObserver) new IntersectionObserver(function (e) { onscreen = e[0].isIntersecting; if (onscreen) loop(); }).observe(stage);

    function sync() {   // which papers survive the list filters
      var A = areaSel();
      if (O.visible) live = O.visible();
      else { live = {}; PUBS.forEach(function (p, i) { if (!A || p.ar === A) live[i] = 1; }); }
      root.querySelectorAll('.dp-leg').forEach(function (b) {
        b.setAttribute('aria-pressed', A === b.dataset.area);
        b.classList.toggle('dp-off', !!A && A !== b.dataset.area);
      });
      needs = true;
    }
    function draw() {
      var P2 = pal(), cy = Math.cos(V.yaw), sy = Math.sin(V.yaw), cp = Math.cos(V.pitch), sp = Math.sin(V.pitch);
      var s = Math.min(W, H) * 0.45 * V.zoom, cx = W / 2, cyy = H / 2, i, k;
      for (i = 0; i < N; i++) {
        var x1 = X[i] * cy - Z[i] * sy, z1 = X[i] * sy + Z[i] * cy;
        var y1 = Y[i] * cp - z1 * sp, z2 = Y[i] * sp + z1 * cp;
        var f = 3.4 / (3.4 - z2);
        SX[i] = cx + x1 * s * f; SY[i] = cyy - y1 * s * f; DEP[i] = z2;
        var on = !!live[PAP[i]] && (!hits || hits[i] !== undefined);
        ACT[i] = on ? 1 : 0;
        RAD[i] = (1.15 + 1.35 * f) * (hits && hits[i] !== undefined ? 1.45 : 1) * (hoverP === PAP[i] ? 1.5 : 1);
      }
      order.sort(function (a, b) { return DEP[a] - DEP[b]; });
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0); ctx.clearRect(0, 0, W, H);
      for (var pass = 0; pass < 2; pass++) {
        for (k = 0; k < N; k++) {
          i = order[k];
          if (ACT[i] !== pass) continue;
          var a;
          if (!ACT[i]) a = 0.10;
          else if (hoverP >= 0) a = hoverP === PAP[i] ? 1 : 0.22;
          else a = 0.45 + 0.5 * Math.max(0, Math.min(1, (DEP[i] + 1) / 2));
          ctx.globalAlpha = a;
          ctx.fillStyle = ACT[i] ? P2[COL[i]] : P2[9];
          ctx.beginPath(); ctx.arc(SX[i], SY[i], RAD[i], 0, 6.2832); ctx.fill();
        }
      }
      ctx.globalAlpha = 1;
      if (hoverI >= 0) {
        ctx.lineWidth = 2; ctx.strokeStyle = P2[10];
        ctx.beginPath(); ctx.arc(SX[hoverI], SY[hoverI], RAD[hoverI] + 3, 0, 6.2832); ctx.stroke();
      }
    }
    var raf = 0;
    function loop() {
      if (raf) return;
      raf = requestAnimationFrame(function step() {
        raf = 0;
        if (!onscreen) return;
        var moving = false;
        if (T) {
          var d = 0;
          ['yaw', 'pitch', 'zoom'].forEach(function (k) { var dv = (T[k] - V[k]) * 0.09; V[k] += dv; d += Math.abs(dv); });
          moving = true; if (d < 1e-4) T = null;
        } else if (spin && !drag && hoverI < 0) { V.yaw += 0.0018; moving = true; }
        if (moving || needs) { draw(); needs = false; }
        loop();
      });
    }

    // ----- picking + tooltip -----
    function pick(mx, my) {
      var best = -1, bd = 0, r2 = 144;
      for (var i = 0; i < N; i++) {
        if (!ACT[i]) continue;
        var dx = SX[i] - mx, dy = SY[i] - my, dd = dx * dx + dy * dy;
        if (dd < r2 && (best < 0 || DEP[i] > bd)) { best = i; bd = DEP[i]; }
      }
      return best;
    }
    function showTip(i, mx, my) {
      var p = PUBS[PAP[i]];
      tip.innerHTML = '<span class="dp-tip-area"><span class="dp-sw" style="background:' + pal()[COL[i]] + '"></span>' + esc(AREA[p.ar]) + '</span>' +
        '<b>' + esc(p.t) + '</b>' + '<span style="color:var(--p-muted)">' + esc(p.v) + ' ' + p.y + '</span><br><q>' + esc(M.snip[i]) + '</q>';
      tip.hidden = false;
      var tw = tip.offsetWidth, th = tip.offsetHeight;
      var x = mx + 16, y = my + 16;
      if (x + tw > W - 8) x = mx - tw - 16;
      if (y + th > H - 8) y = Math.max(8, my - th - 16);
      tip.style.left = Math.max(8, x) + 'px'; tip.style.top = y + 'px';
    }
    function hover(i, mx, my) {
      if (i !== hoverI) { hoverI = i; hoverP = i >= 0 ? PAP[i] : -1; needs = true; loop(); }
      cv.classList.toggle('dp-pointing', i >= 0);
      if (i >= 0) showTip(i, mx, my); else tip.hidden = true;
    }
    function local(e) { var r = cv.getBoundingClientRect(); return [e.clientX - r.left, e.clientY - r.top]; }
    var pointers = {}, pinch = 0;
    cv.addEventListener('pointerdown', function (e) {
      pointers[e.pointerId] = local(e); cv.setPointerCapture(e.pointerId);
      var ids = Object.keys(pointers);
      if (ids.length === 2) { var a = pointers[ids[0]], b = pointers[ids[1]]; pinch = Math.hypot(a[0] - b[0], a[1] - b[1]); }
      drag = { x: e.clientX, y: e.clientY, moved: 0 }; T = null;
    });
    cv.addEventListener('pointermove', function (e) {
      var m = local(e);
      if (pointers[e.pointerId]) pointers[e.pointerId] = m;
      var ids = Object.keys(pointers);
      if (ids.length === 2 && pinch) {
        var a = pointers[ids[0]], b = pointers[ids[1]], d = Math.hypot(a[0] - b[0], a[1] - b[1]);
        V.zoom = Math.max(0.6, Math.min(5, V.zoom * d / pinch)); pinch = d; needs = true; loop(); return;
      }
      if (drag && pointers[e.pointerId]) {
        var dx = e.clientX - drag.x, dy = e.clientY - drag.y; drag.x = e.clientX; drag.y = e.clientY; drag.moved += Math.abs(dx) + Math.abs(dy);
        if (drag.moved > 4) {
          cv.classList.add('dp-dragging'); hover(-1);
          V.yaw += dx * 0.008; if (e.pointerType !== 'touch') V.pitch = Math.max(-1.45, Math.min(1.45, V.pitch + dy * 0.008)); needs = true; loop();
        }
        return;
      }
      hover(pick(m[0], m[1]), m[0], m[1]);
    });
    function up(e) {
      var wasClick = drag && drag.moved <= 4 && Object.keys(pointers).length === 1;
      delete pointers[e.pointerId]; pinch = 0; cv.classList.remove('dp-dragging');
      if (wasClick) {
        var m = local(e), i = pick(m[0], m[1]);
        if (i >= 0) {
          if (e.pointerType === 'touch' && hoverI !== i) hover(i, m[0], m[1]);   // first tap previews
          else O.goTo(PUBS[PAP[i]].id);
        } else hover(-1);
      }
      if (!Object.keys(pointers).length) drag = null;
    }
    cv.addEventListener('pointerup', up);
    cv.addEventListener('pointercancel', up);
    cv.addEventListener('pointerleave', function (e) { if (e.pointerType === 'mouse' && !drag) hover(-1); });
    cv.addEventListener('wheel', function (e) {          // zoom only with ctrl/⌘ so the page still scrolls
      if (!e.ctrlKey && !e.metaKey) return;
      e.preventDefault(); V.zoom = Math.max(0.6, Math.min(5, V.zoom * Math.exp(-e.deltaY * 0.002))); needs = true; loop();
    }, { passive: false });
    function zoomBy(f) { T = { yaw: V.yaw, pitch: V.pitch, zoom: Math.max(0.6, Math.min(5, (T ? T.zoom : V.zoom) * f)) }; loop(); }
    $('#dp-zin').addEventListener('click', function () { zoomBy(1.35); });
    $('#dp-zout').addEventListener('click', function () { zoomBy(1 / 1.35); });
    var spinBtn = $('#dp-spin');
    function setSpin(on) { spin = on; spinBtn.setAttribute('aria-pressed', on); spinBtn.textContent = on ? '❚❚' : '▶'; spinBtn.title = on ? 'Pause rotation' : 'Rotate'; loop(); }
    setSpin(spin);
    spinBtn.addEventListener('click', function () { setSpin(!spin); });
    $('#dp-reset-view').addEventListener('click', function () { clearHits(); T = { yaw: V.yaw + 0.0001, pitch: -0.3, zoom: 1 }; loop(); });
    if (mqDark && mqDark.addEventListener) mqDark.addEventListener('change', function () { needs = true; loop(); legend(); });

    // ----- legend (click = filter the list too) -----
    function legend() {
      var P2 = pal(), papers = {};
      for (var i = 0; i < N; i++) papers[PAP[i]] = 1;
      $('#dp-legend').innerHTML = O.areas.map(function (a, k) {
        var n = Object.keys(papers).filter(function (j) { return PUBS[j].ar === a[0]; }).length;
        return '<button type="button" class="dp-leg" data-area="' + a[0] + '" aria-pressed="false"><span class="dp-sw" style="background:' + P2[k] + '"></span>' + esc(a[1]) + '</button>';
      }).join('');
      sync();
    }
    $('#dp-legend').addEventListener('click', function (e) {
      var b = e.target.closest('.dp-leg'); if (!b) return;
      var a = b.dataset.area;
      if (O.toggleArea) O.toggleArea(a); else { localArea = localArea === a ? null : a; sync(); loop(); }
    });

    // ----- questions -----
    function face(list) {        // turn the camera toward the centroid of the hits
      var x = 0, y = 0, z = 0; list.forEach(function (h) { x += X[h[0]]; y += Y[h[0]]; z += Z[h[0]]; });
      x /= list.length; y /= list.length; z /= list.length;
      var yaw = Math.atan2(x, z), z1 = x * Math.sin(yaw) + z * Math.cos(yaw), pitch = Math.atan2(y, z1);
      yaw += Math.round((V.yaw - yaw) / 6.2832) * 6.2832;
      T = { yaw: yaw, pitch: Math.max(-1.2, Math.min(1.2, pitch)), zoom: 1.25 };
      setSpin(false);
    }
    function showHits(list, label) {
      hits = {}; list.forEach(function (h) { hits[h[0]] = h[1]; });
      face(list); needs = true; loop();
      var best = [], seen = {};
      list.forEach(function (h) { var p = PAP[h[0]]; if (!seen[p]) { seen[p] = 1; best.push(h); } });
      var P2 = pal();
      $('#dp-answers').innerHTML = '<div class="dp-ans-head"><span>Closest papers</span><button type="button" class="dp-linkbtn" id="dp-clearq">Clear</button></div>' +
        best.slice(0, 8).map(function (h) {
          var p = PUBS[PAP[h[0]]];
          return '<button type="button" class="dp-ans" data-id="' + p.id + '"><span class="dp-ans-t"><span class="dp-sw" style="background:' + P2[COL[h[0]]] + '"></span>' +
            esc(p.t) + '</span><span class="dp-ans-m">' + esc(p.v) + ' ' + p.y + '</span></button>';
        }).join('');
      var aside = root.querySelector('.dp-ask'), ans = $('#dp-answers');
      if (aside.scrollHeight > aside.clientHeight) aside.scrollTo({ top: ans.offsetTop - aside.offsetTop - 8, behavior: 'smooth' });
    }
    function clearHits() {
      hits = null; needs = true; loop(); $('#dp-answers').innerHTML = '';
      root.querySelectorAll('.dp-q').forEach(function (b) { b.setAttribute('aria-pressed', 'false'); });
    }
    $('#dp-qs').innerHTML = M.questions.map(function (q, k) {
      return '<button type="button" class="dp-q" data-k="' + k + '" aria-pressed="false">' + esc(q.q) + '</button>';
    }).join('');
    $('#dp-qs').addEventListener('click', function (e) {
      var b = e.target.closest('.dp-q'); if (!b) return;
      if (b.getAttribute('aria-pressed') === 'true') { clearHits(); return; }
      root.querySelectorAll('.dp-q').forEach(function (x) { x.setAttribute('aria-pressed', x === b); });
      showHits(M.questions[+b.dataset.k].hits);
    });
    $('#dp-answers').addEventListener('click', function (e) {
      if (e.target.closest('#dp-clearq')) { clearHits(); return; }
      var b = e.target.closest('.dp-ans'); if (b) O.goTo(b.dataset.id);
    });
    $('#dp-answers').addEventListener('mouseover', function (e) {
      var b = e.target.closest('.dp-ans'); var p = b ? idx[b.dataset.id] : -1;
      if (p !== hoverP) { hoverP = p; needs = true; loop(); }
    });
    $('#dp-answers').addEventListener('mouseleave', function () { hoverP = -1; needs = true; loop(); });

    // live questions: same embedding model as the map, run in the browser
    var modelP = null, embP = null, status = $('#dp-askstatus'), status0 = status.innerHTML;
    function model() {
      if (!modelP) modelP = import(O.tjs).then(function (m) {
        m.env.allowLocalModels = false;
        return m.pipeline('feature-extraction', M.model, { dtype: 'q8' });
      });
      return modelP;
    }
    function emb() {
      if (!embP) embP = fetch(O.emb).then(function (r) { if (!r.ok) throw r.status; return r.arrayBuffer(); }).then(function (b) { return new Int8Array(b); });
      return embP;
    }
    $('#dp-askform').addEventListener('submit', function (e) {
      e.preventDefault();
      var q = $('#dp-askq').value.trim(); if (!q) return;
      root.querySelectorAll('.dp-q').forEach(function (x) { x.setAttribute('aria-pressed', 'false'); });
      status.textContent = modelP ? 'Searching…' : 'Loading the embedding model (once, about 23 MB)…';
      Promise.all([model(), emb()]).then(function (r) {
        status.textContent = 'Searching…';
        return r[0](q, { pooling: 'mean', normalize: true }).then(function (t) { return [t.data, r[1]]; });
      }).then(function (r) {
        var v = r[0], E = r[1], d = M.dim, sc = [];
        for (var i = 0; i < N; i++) { var s = 0, o = i * d; for (var k = 0; k < d; k++) s += v[k] * E[o + k]; sc.push([i, s / M.scale]); }
        sc.sort(function (a, b) { return b[1] - a[1]; });
        showHits(sc.slice(0, 60));
        status.innerHTML = status0;
      }).catch(function () {
        modelP = null;
        O.fallback(q, status);
      });
    });

    legend();
    $('#dp-mapcap').innerHTML = 'Each dot is a passage of about 150 words. The map has ' + N.toLocaleString('en') + ' passages from ' +
      Object.keys(PAP.reduce(function (o, p) { o[p] = 1; return o; }, {})).length + ' papers. Passages were embedded with ' +
      '<a href="https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2" target="_blank" rel="noopener">all-MiniLM-L6-v2</a> ' +
      'and projected to 3D with UMAP, so nearby dots discuss similar ideas. Color shows the research area of the paper. ' +
      (O.capNote || '');
    loop();
    return { sync: sync };
}
