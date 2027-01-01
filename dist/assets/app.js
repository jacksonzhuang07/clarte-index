// Clarté Index — Lightweight Progressive Filtering & Sorting
document.addEventListener("DOMContentLoaded", () => {
  const listEl = document.getElementById("organic-clinic-list");
  if (!listEl) return;

  const sortSel = document.getElementById("sort-clinics");
  const hoodSel = document.getElementById("filter-neighborhood");
  const bilingualCb = document.getElementById("filter-bilingual");
  const fitzCb = document.getElementById("filter-fitzpatrick");
  const countEl = document.getElementById("visible-clinic-count");

  const cards = Array.from(listEl.querySelectorAll(".clinic-card"));

  function applyFilters() {
    const hood = hoodSel ? hoodSel.value : "all";
    const needBi = bilingualCb ? bilingualCb.checked : false;
    const needFitz = fitzCb ? fitzCb.checked : false;
    const sortBy = sortSel ? sortSel.value : "default";

    let visible = cards.filter(card => {
      if (hood !== "all" && card.dataset.neighborhood !== hood) return false;
      if (needBi && card.dataset.bilingual !== "true") return false;
      if (needFitz && card.dataset.fitzpatrick !== "true") return false;
      return true;
    });

    visible.sort((a, b) => {
      if (sortBy === "name") {
        return a.dataset.name.localeCompare(b.dataset.name);
      }
      if (sortBy === "score") {
        return parseFloat(b.dataset.score || "-1") - parseFloat(a.dataset.score || "-1");
      }
      return parseInt(a.dataset.order || "0", 10) - parseInt(b.dataset.order || "0", 10);
    });

    cards.forEach(c => (c.style.display = "none"));
    visible.forEach(c => {
      c.style.display = "block";
      listEl.appendChild(c);
    });

    if (countEl) {
      const isFr = (document.documentElement.lang || "").toLowerCase().startsWith("fr");
      if (isFr) {
        countEl.textContent =
          visible.length === cards.length
            ? `${visible.length} cliniques affichées`
            : `${visible.length} sur ${cards.length} cliniques affichées`;
      } else {
        countEl.textContent =
          visible.length === cards.length
            ? `Showing ${visible.length} clinics`
            : `Showing ${visible.length} of ${cards.length} clinics`;
      }
    }
  }

  [sortSel, hoodSel, bilingualCb, fitzCb].forEach(el => {
    if (el) el.addEventListener("change", applyFilters);
  });

  applyFilters();
});
