/* Back An Athlete website. All the settings you need to change are in BAA_CONFIG. */
const BAA_CONFIG = {
  whatsapp: "",            // official WhatsApp number with country code, digits only, e.g. "919812345678"
  email: "",               // official email on our own domain (to be confirmed), e.g. "hello@backanathlete.com"
  gmail: "",               // the existing Back An Athlete Gmail address
  social: {                // full links to the official accounts
    instagram: "",         // e.g. "https://www.instagram.com/<handle>/" (the account already exists)
    x: "",
    youtube: ""
  },
  forms: {                 // free Tally form links, e.g. "https://tally.so/r/abc123"
    athlete: "",           // athlete application form. The eligibility answers are passed on as age, sport, level, coach, need
    donor: "",             // donor waitlist
    report: ""             // report fraud or a concern
  },
  donationsOpen: false,    // true once the NGO agreement and payment setup are in place
  donateUrl: "",           // payment page link when donations open
  preview: true            // false hides the "preview" bar
};

document.documentElement.classList.add("js");
{
  const C = BAA_CONFIG;
  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const esc = (s) => String(s).replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
  const inr = (n) => "₹" + Number(n).toLocaleString("en-IN");

  // menu
  const btn = $(".menu-btn"), nav = $("#site-nav");
  btn?.addEventListener("click", () => btn.setAttribute("aria-expanded", String(nav.classList.toggle("open"))));

  // language: opens this page through Google Translate in the chosen language
  $("#lang")?.addEventListener("change", (e) => {
    const tl = e.target.value;
    if (!tl) return;
    location.href = `https://translate.google.com/translate?sl=en&tl=${tl}&u=${encodeURIComponent(location.href)}`;
  });

  // photos: if a photo can't load, the bright panel behind it shows instead
  $$(".photo img").forEach((img) => {
    const fail = () => img.closest(".photo").classList.add("fail");
    if (img.complete && img.naturalWidth === 0) fail();
    img.addEventListener("error", fail);
  });

  // "opens at launch" dialog
  const dlg = $("#soon");
  const soon = (title, body) => {
    if (!dlg) return;
    $("h3", dlg).textContent = title;
    $("p", dlg).textContent = body;
    dlg.showModal ? dlg.showModal() : dlg.setAttribute("open", "");
  };
  $$("[data-close]").forEach((b) => b.addEventListener("click", () => dlg.close()));
  const wire = (el, url, title, body) => {
    if (url) { el.href = url; if (/^https?:/.test(url)) { el.target = "_blank"; el.rel = "noopener"; } }
    else el.addEventListener("click", (e) => { e.preventDefault(); soon(title, body); });
  };
  $$("[data-wa]").forEach((el) => wire(el, C.whatsapp ? `https://wa.me/${C.whatsapp}?text=${encodeURIComponent(el.dataset.wa || "Hello Back An Athlete, I'd like to know more.")}` : "",
    "WhatsApp opens at launch", "Our official WhatsApp number will be listed here before the pilot opens."));
  const names = { instagram: "Instagram", x: "X", youtube: "YouTube" };
  $$("[data-social]").forEach((el) => wire(el, (C.social || {})[el.dataset.social], `Our ${names[el.dataset.social]} link is coming`, "We'll add the link to our official account here very soon."));
  $$("[data-form=athlete]").forEach((el) => wire(el, C.forms.athlete, "Applications open soon", "The athlete application form goes live shortly. Check back here, or ask your coach or academy to get in touch."));
  $$("[data-form=donor]").forEach((el) => wire(el, C.forms.donor, "The donor waitlist opens soon", "We can't accept donations until our NGO partner and payment setup are in place. The waitlist form goes live shortly."));
  $$("[data-form=report]").forEach((el) => wire(el, C.forms.report, "Reporting opens at launch", "Until then, if anyone asks an athlete for money in our name, please don't pay. Our official contact details will be listed here."));
  $$("[data-email]").forEach((el) => { if (C.email) { el.textContent = C.email; el.href = "mailto:" + C.email; } else { el.textContent = "listed at launch"; el.removeAttribute("href"); } });
  $$("[data-gmail]").forEach((el) => { if (C.gmail) { el.textContent = C.gmail; el.href = "mailto:" + C.gmail; } else { el.textContent = "listed soon"; el.removeAttribute("href"); } });
  if (!C.preview) $$(".preview-bar").forEach((b) => b.remove());

  // campaign cards
  const PLAY = '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="10" fill="none" stroke="currentColor" stroke-width="2"/><path d="M10 8.5v7l6-3.5z" fill="currentColor"/></svg>';
  const yt = (v) => (String(v || "").match(/(?:v=|youtu\.be\/|embed\/|shorts\/)([\w-]{11})/) || [, /^[\w-]{11}$/.test(v || "") ? v : ""])[1];
  const data = typeof BAA_CAMPAIGNS !== "undefined" ? BAA_CAMPAIGNS : [];
  const goal = (c) => c.budget.reduce((s, b) => s + b[1], 0);
  const pct = (c) => Math.min(100, Math.round((c.raised / goal(c)) * 100));
  const card = (c) => `
    <div class="camp-wrap"><a class="camp" href="campaign.html#${esc(c.id)}">
      <div class="pic"><img src="${esc(c.img)}" alt="" loading="lazy" width="640" height="400">${c.example ? '<span class="badge">EXAMPLE</span>' : ""}<span class="badge v">✓ Verified</span>${c.pb ? `<span class="pb"><b>${esc(c.pb[0])}</b>${esc(c.pb[1])}</span>` : ""}</div>
      <div class="body">
        <div class="tags"><span>${esc(c.sport)}</span><span>${esc(c.state)}</span><span>${esc(c.gender)}</span></div>
        <h3>${esc(c.title)}</h3>
        <div class="money"><b>${inr(c.raised)}</b><span>raised of ${inr(goal(c))}</span></div>
        <div class="bar" role="progressbar" aria-valuenow="${pct(c)}" aria-valuemin="0" aria-valuemax="100" aria-label="${pct(c)}% funded"><i style="width:${pct(c)}%"></i></div>
        <div class="meta"><span>${c.supporters} supporters</span><span>${c.daysLeft} days left</span></div>
      </div>
    </a><a class="watch-btn" href="campaign.html#${esc(c.id)}-watch">${PLAY}Watch me compete</a></div>`;
  const featured = $("#featured");
  if (featured) featured.innerHTML = data.slice(0, 3).map(card).join("");

  const list = $("#campaigns");
  if (list) {
    const f = { q: $("#f-q"), sport: $("#f-sport"), state: $("#f-state"), gender: $("#f-gender") };
    const uniq = (k) => [...new Set(data.map((c) => c[k]))].sort();
    for (const k of ["sport", "state", "gender"]) f[k].insertAdjacentHTML("beforeend", uniq(k).map((v) => `<option>${esc(v)}</option>`).join(""));
    const render = () => {
      const q = f.q.value.trim().toLowerCase();
      const out = data.filter((c) => (!f.sport.value || c.sport === f.sport.value) && (!f.state.value || c.state === f.state.value) &&
        (!f.gender.value || c.gender === f.gender.value) && (!q || (c.title + c.sport + c.state).toLowerCase().includes(q)));
      list.innerHTML = out.map(card).join("");
      $("#count").textContent = `${out.length} campaign${out.length === 1 ? "" : "s"}`;
      $("#none").hidden = out.length > 0;
    };
    Object.values(f).forEach((el) => el.addEventListener("input", render));
    $("#f-reset").addEventListener("click", () => { Object.values(f).forEach((el) => (el.value = "")); render(); });
    render();
  }

  // single campaign page (campaign.html#id)
  const page = $("#campaign");
  if (page) {
    const show = () => {
      const h = location.hash.slice(1), wantWatch = h.endsWith("-watch");
      const c = data.find((x) => x.id === h.replace(/-watch$/, "")) || data[0];
      if (!c) return;
      document.title = c.title + " | Back An Athlete";
      const g = goal(c), p = pct(c);
      const rows = c.budget.map((b) => `<tr><td>${esc(b[0])}</td><td>${esc(b[2])}</td><td class="r">${inr(b[1])}</td></tr>`).join("");
      const share = `${c.title}: ${location.href}`;
      page.innerHTML = `
        <div class="stack" style="gap:16px">
          ${c.example ? '<p class="notice" style="display:block"><strong>Example campaign.</strong> This shows what a campaign page will look like. The athlete and figures are illustrative, not real.</p>' : ""}
          <div class="tags"><span>${esc(c.sport)}</span><span>${esc(c.state)}</span><span>${esc(c.gender)}, ${c.age}</span><span>${esc(c.level)}</span></div>
          <h1 style="font-size:clamp(30px,4vw,46px)">${esc(c.title)}</h1>
        </div>
        <div class="camp-page" style="margin-top:24px">
          <div>
            <div class="pic"><img src="${esc(c.img)}" alt="" width="640" height="400"><span class="badge v">✓ Verified by Back An Athlete</span></div>
            <nav class="tabs" aria-label="Campaign sections"><a href="#story-${esc(c.id)}">Story</a><a href="#watch-${esc(c.id)}">Watch me compete</a><a href="#budget-${esc(c.id)}">Budget</a><a href="#updates-${esc(c.id)}">Updates</a><a href="#report-${esc(c.id)}">Reports</a></nav>
            <section id="story-${esc(c.id)}" class="stack" style="gap:12px"><h2 style="font-size:28px">The story</h2><p>${esc(c.story)}</p><p><strong>${esc(c.goal_note)}</strong></p>
              <h3 style="margin-top:8px">Results so far</h3><ul class="checks">${c.results.map((r) => `<li>${esc(r)}</li>`).join("")}</ul>
              ${c.instagram ? `<p class="small">Follow ${esc(c.name || "the athlete")} on Instagram: <a href="https://www.instagram.com/${esc(c.instagram.replace(/^@/, ""))}/" target="_blank" rel="noopener">@${esc(c.instagram.replace(/^@/, ""))}</a></p>` : ""}</section>
            <section id="watch-${esc(c.id)}" class="stack" style="gap:14px;margin-top:36px"><h2 style="font-size:28px">Watch me compete</h2>
              <p class="small">The events ${c.gender === "Women" ? "she" : "he"}'ll compete in from now through next season, so you can watch and cheer${c.example ? " (example dates)" : ""}.</p>
              ${(c.events || []).length ? `<ul class="events">${c.events.map((e) => `<li><b>${esc(e[0])}</b><span>${esc(e[1])}</span><small>${esc(e[2])}</small></li>`).join("")}</ul>` : '<p class="small">Events will be listed here.</p>'}
              <div class="video">${yt(c.video) ? `<iframe src="https://www.youtube-nocookie.com/embed/${yt(c.video)}" title="Video: ${esc(c.title)}" loading="lazy" allow="accelerometer; encrypted-media; gyroscope; picture-in-picture; fullscreen" allowfullscreen></iframe>` : `<div class="video-empty">${PLAY}<p><strong>A video from the athlete</strong><br>Training, competing, or a message to supporters. ${c.example ? "Each real campaign will have one here." : "Coming soon."}</p></div>`}</div></section>
            <section id="budget-${esc(c.id)}" class="stack" style="gap:12px;margin-top:36px"><h2 style="font-size:28px">Itemised budget</h2>
              <p class="small">Every item is approved before the campaign goes live. We oversee every spend: some needs are paid directly, and some money goes to the athlete for approved items, always against bills.</p>
              <div style="overflow-x:auto"><table class="budget"><thead><tr><th>Need</th><th>How it's paid</th><th class="r">Cost</th></tr></thead><tbody>${rows}</tbody><tfoot><tr><td colspan="2">Athlete's needs</td><td class="r">${inr(g)}</td></tr></tfoot></table></div></section>
            <section id="updates-${esc(c.id)}" class="stack" style="gap:12px;margin-top:36px"><h2 style="font-size:28px">Updates</h2><ul class="timeline">${c.updates.map((u) => `<li><b>${esc(u[0])}</b>${esc(u[1])}</li>`).join("")}</ul></section>
            <section id="report-${esc(c.id)}" class="stack" style="gap:12px;margin-top:36px"><h2 style="font-size:28px">Reports</h2><p>Once the money is spent, we publish a report here and email it to every supporter: the amount raised, the fees deducted, the net amount spent, each item with its bill, and the athlete's results. The partner NGO confirms the figures.</p><p>About 3 months after the campaign closes, a progress report shows where the athlete is then.</p></section>
          </div>
          <aside class="give" aria-label="Back this athlete">
            <div class="money"><b>${inr(c.raised)}</b><span>raised of ${inr(g)}</span></div>
            <div class="bar"><i style="width:${p}%"></i></div>
            <div class="meta" style="border:0;padding:0"><span><strong>${p}%</strong> funded · ${c.supporters} supporters</span><span>${c.daysLeft} days left</span></div>
            <div class="amounts" role="group" aria-label="Choose an amount">${[500, 1000, 2500, 5000].map((a, i) => `<button type="button" aria-pressed="${i === 1}" data-amt="${a}">${inr(a)}</button>`).join("")}</div>
            <a class="btn btn-acc" href="#" id="give-btn">Back this athlete</a>
            <a class="btn btn-wa" href="https://wa.me/?text=${encodeURIComponent(share)}" target="_blank" rel="noopener">Share on WhatsApp</a>
            <button class="btn btn-line btn-sm" type="button" id="copy">Copy link</button>
            <p class="small">Minimum gift ₹500. Donations go to our registered NGO partner, which issues a tax receipt under section 133 (formerly 80G) where applicable.</p>
          </aside>
        </div>`;
      $$(".amounts button", page).forEach((b) => b.addEventListener("click", () => { $$(".amounts button", page).forEach((x) => x.setAttribute("aria-pressed", "false")); b.setAttribute("aria-pressed", "true"); }));
      $("#give-btn").addEventListener("click", (e) => {
        if (C.donationsOpen && C.donateUrl) return void (e.currentTarget.href = C.donateUrl);
        e.preventDefault();
        soon("Pilot opening soon", "We'll start accepting donations once our NGO partner and payment setup are in place. Join the waitlist and we'll invite you to give the moment campaigns go live.");
      });
      $("#copy").addEventListener("click", async (e) => {
        try { await navigator.clipboard.writeText(location.href); e.target.textContent = "Link copied"; } catch { e.target.textContent = "Copy the address bar link"; }
      });
      if (wantWatch) requestAnimationFrame(() => document.getElementById("watch-" + c.id)?.scrollIntoView());
      else window.scrollTo(0, 0);
    };
    show();
    window.addEventListener("hashchange", () => { if (data.some((x) => x.id === location.hash.slice(1).replace(/-watch$/, ""))) show(); });
  }

  // athlete eligibility questions, then on to the application form (no instant result: the team reviews every application)
  const elig = $("#eligibility");
  elig?.addEventListener("submit", (e) => {
    e.preventDefault();
    const names = ["age", "sport", "level", "coach", "need"];
    const a = Object.fromEntries(names.map((n) => [n, elig.querySelector(`input[name="${n}"]:checked`)?.value]));
    const err = $("#elig-err"), young = $("#elig-young");
    if (names.some((n) => !a[n])) { err.hidden = false; err.focus(); return; }
    err.hidden = true;
    if (a.age === "no") { young.classList.add("show"); young.focus(); return; }
    young.classList.remove("show");
    if (!C.forms.athlete) return soon("The application form opens soon", "Thank you. The application form goes live shortly. Please check back here.");
    location.href = C.forms.athlete + (C.forms.athlete.includes("?") ? "&" : "?") + new URLSearchParams(a);
  });

  // count-up numbers
  const counters = $$("[data-count]");
  const runCount = (el) => {
    const end = Number(el.dataset.count), pre = el.dataset.pre || "", suf = el.dataset.suf || "";
    const reduce = matchMedia("(prefers-reduced-motion: reduce)").matches;
    if (reduce) { el.innerHTML = pre + end.toLocaleString("en-IN") + suf; return; }
    const t0 = performance.now(), dur = 1200;
    const step = (t) => { const k = Math.min(1, (t - t0) / dur), v = Math.round(end * (1 - Math.pow(1 - k, 3)));
      el.innerHTML = pre + v.toLocaleString("en-IN") + suf; if (k < 1) requestAnimationFrame(step); };
    requestAnimationFrame(step);
  };
  // reveal on scroll
  const io = "IntersectionObserver" in window ? new IntersectionObserver((es) => es.forEach((e) => {
    if (!e.isIntersecting) return;
    e.target.classList.add("in");
    if (e.target.dataset.count) runCount(e.target);
    io.unobserve(e.target);
  }), { threshold: 0.2 }) : null;
  $$(".reveal, [data-count]").forEach((el) => io ? io.observe(el) : (el.classList.add("in"), el.dataset.count && runCount(el)));

  // performance chart (example season: 100m times)
  const chart = $("#perf-chart");
  if (chart) {
    const pts = [12.42, 12.35, 12.31, 12.24, 12.19, 12.1, 12.06, 11.98, 11.94];
    const labels = ["Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"];
    const draw = () => {
      const W = chart.clientWidth, H = chart.clientHeight, pad = { l: 44, r: 16, t: 20, b: 28 };
      const lo = 11.85, hi = 12.5;
      const x = (i) => pad.l + (i * (W - pad.l - pad.r)) / (pts.length - 1);
      const y = (v) => pad.t + ((v - lo) / (hi - lo)) * (H - pad.t - pad.b);
      const line = pts.map((v, i) => `${i ? "L" : "M"}${x(i).toFixed(1)} ${y(v).toFixed(1)}`).join("");
      const area = line + `L${x(pts.length - 1)} ${H - pad.b}L${x(0)} ${H - pad.b}Z`;
      const grid = [12.4, 12.2, 12.0].map((v) => `<path d="M${pad.l} ${y(v)}H${W - pad.r}" stroke="#2B4683"/><text x="${pad.l - 8}" y="${y(v) + 4}" text-anchor="end" fill="#8A96BA" font-size="12">${v.toFixed(1)}s</text>`).join("");
      const ticks = labels.map((l, i) => (W < 520 && i % 2) ? "" : `<text x="${x(i)}" y="${H - 8}" text-anchor="middle" fill="#8A96BA" font-size="12">${l}</text>`).join("");
      const last = pts.length - 1;
      chart.innerHTML = `<svg viewBox="0 0 ${W} ${H}" role="img" aria-label="Example: 100m time falling from 12.42s in April to 11.94s in December">
        <defs><linearGradient id="pa" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F37A0C" stop-opacity=".45"/><stop offset="1" stop-color="#F37A0C" stop-opacity="0"/></linearGradient></defs>
        ${grid}${ticks}<path d="${area}" fill="url(#pa)"/><path d="${line}" fill="none" stroke="#F37A0C" stroke-width="3.5" stroke-linejoin="round" stroke-linecap="round"/>
        <circle cx="${x(last)}" cy="${y(pts[last])}" r="7" fill="#FFB020" stroke="#081A45" stroke-width="3"/>
        <text x="${x(last) - 12}" y="${y(pts[last]) - 14}" text-anchor="end" fill="#fff" font-weight="800" font-size="15">PB 11.94s</text></svg>`;
    };
    const ro = new ResizeObserver(draw); ro.observe(chart);
  }

  $$("[data-year]").forEach((el) => (el.textContent = new Date().getFullYear()));
}
