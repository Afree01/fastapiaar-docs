{
  // Pewarnaan kode (highlight.js dimuat dari CDN; jika gagal, kode tetap tampil polos).
  if (window.hljs) {
    hljs.configure({ ignoreUnescapedHTML: true });
    document.querySelectorAll(".prose pre code").forEach((block) => {
      const lang = [...block.classList].find((c) => c.startsWith("language-"));
      if (!lang || hljs.getLanguage(lang.slice(9))) hljs.highlightElement(block);
    });
  }

  // Tombol salin di setiap blok kode.
  document.querySelectorAll(".prose pre").forEach((pre) => {
    const button = document.createElement("button");
    button.type = "button";
    button.className = "copy-button";
    button.textContent = "Salin";
    button.addEventListener("click", async () => {
      try {
        await navigator.clipboard.writeText(pre.querySelector("code")?.innerText ?? pre.innerText);
        button.textContent = "Tersalin";
      } catch {
        button.textContent = "Gagal";
      }
      setTimeout(() => (button.textContent = "Salin"), 1500);
    });
    pre.appendChild(button);
  });

  // Saring menu samping.
  const filter = document.getElementById("docs-filter");
  const empty = document.getElementById("docs-filter-empty");
  filter?.addEventListener("input", () => {
    const q = filter.value.trim().toLowerCase();
    let shown = 0;
    document.querySelectorAll(".docs-group").forEach((group) => {
      let groupShown = 0;
      group.querySelectorAll("li").forEach((li) => {
        const match = !q || li.querySelector("a").dataset.search.includes(q);
        li.hidden = !match;
        if (match) groupShown++;
      });
      group.hidden = groupShown === 0;
      shown += groupShown;
    });
    empty.hidden = shown > 0;
  });

  // Menu tertutup di layar kecil supaya isi langsung terlihat.
  const menu = document.querySelector(".docs-menu");
  if (menu && window.matchMedia("(max-width: 800px)").matches) menu.open = false;

  // Tandai bagian yang sedang dibaca di "Di halaman ini".
  const tocLinks = [...document.querySelectorAll(".docs-toc a")];
  if (tocLinks.length && "IntersectionObserver" in window) {
    const byId = new Map(tocLinks.map((a) => [decodeURIComponent(a.hash.slice(1)), a]));
    const observer = new IntersectionObserver(
      (entries) => {
        entries.forEach((entry) => {
          if (!entry.isIntersecting) return;
          tocLinks.forEach((a) => a.classList.remove("active"));
          byId.get(entry.target.id)?.classList.add("active");
        });
      },
      { rootMargin: "0px 0px -70% 0px" }
    );
    byId.forEach((_, id) => {
      const heading = document.getElementById(id);
      if (heading) observer.observe(heading);
    });
  }
}
