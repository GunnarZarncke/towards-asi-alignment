/**
 * Opt-in table sorting: table[data-sortable-table], th[data-sortable][data-sort-type].
 * Cells may set data-sort-value for numeric or custom order; otherwise uses textContent.
 */
(function () {
  if (window.__tsaSortableTables) return;
  window.__tsaSortableTables = true;

  function sortValue(cell, type) {
    if (!cell) return type === "number" ? Number.NEGATIVE_INFINITY : "";
    const raw = cell.getAttribute("data-sort-value");
    if (raw !== null && raw !== "") {
      if (type === "number") {
        const n = Number(raw);
        return Number.isFinite(n) ? n : Number.NEGATIVE_INFINITY;
      }
      return String(raw).toLowerCase();
    }
    const text = (cell.textContent || "").trim();
    if (type === "number") {
      const m = text.match(/-?\d+(?:\.\d+)?/);
      return m ? parseFloat(m[0]) : Number.NEGATIVE_INFINITY;
    }
    return text.toLowerCase();
  }

  function rowCell(row, colIndex) {
    const cells = row.querySelectorAll("th, td");
    return cells[colIndex] || null;
  }

  function clearSortState(table) {
    table.querySelectorAll("th[data-sortable]").forEach((th) => {
      th.setAttribute("aria-sort", "none");
    });
  }

  function sortTable(table, colIndex, type, dir) {
    const tbody = table.tBodies[0];
    if (!tbody) return;
    const rows = Array.from(tbody.rows);
    const mult = dir === "desc" ? -1 : 1;
    rows.sort((a, b) => {
      const va = sortValue(rowCell(a, colIndex), type);
      const vb = sortValue(rowCell(b, colIndex), type);
      let cmp = 0;
      if (type === "number") {
        cmp = va < vb ? -1 : va > vb ? 1 : 0;
      } else {
        cmp = String(va).localeCompare(String(vb), undefined, { sensitivity: "base" });
      }
      return cmp * mult;
    });
    rows.forEach((row) => tbody.appendChild(row));
  }

  function initTable(table) {
    const headers = Array.from(table.querySelectorAll("thead th[data-sortable]"));
    if (!headers.length || table.dataset.sortableBound === "1") return;
    table.dataset.sortableBound = "1";

    const defaultCol = table.dataset.sortDefaultCol;
    const defaultDir = table.dataset.sortDefaultDir === "desc" ? "desc" : "asc";
    if (defaultCol !== undefined && defaultCol !== "") {
      const idx = Number(defaultCol);
      const th = headers.find((h) => Number(h.dataset.colIndex) === idx) || headers[idx];
      if (th) {
        const type = th.dataset.sortType === "number" ? "number" : "text";
        clearSortState(table);
        sortTable(table, idx, type, defaultDir);
        th.setAttribute("aria-sort", defaultDir === "desc" ? "descending" : "ascending");
      }
    }

    headers.forEach((th) => {
      const colIndex = Number(th.dataset.colIndex ?? th.cellIndex);
      const type = th.dataset.sortType === "number" ? "number" : "text";
      th.setAttribute("tabindex", "0");
      th.classList.add("sortable-th");

      function activate() {
        const current = th.getAttribute("aria-sort");
        const nextDir =
          current === "ascending" ? "desc" : current === "descending" ? "asc" : "asc";
        clearSortState(table);
        sortTable(table, colIndex, type, nextDir);
        th.setAttribute(
          "aria-sort",
          nextDir === "desc" ? "descending" : "ascending"
        );
      }

      th.addEventListener("click", activate);
      th.addEventListener("keydown", (ev) => {
        if (ev.key === "Enter" || ev.key === " ") {
          ev.preventDefault();
          activate();
        }
      });
    });
  }

  function initAll() {
    document.querySelectorAll("table[data-sortable-table]").forEach(initTable);
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", initAll);
  } else {
    initAll();
  }
})();