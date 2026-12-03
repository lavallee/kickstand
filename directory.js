(function () {
  "use strict";

  const search = document.getElementById("dataset-search");
  const count = document.getElementById("dataset-count");
  const empty = document.getElementById("dataset-empty");
  const reports = Array.from(document.querySelectorAll("#dataset-list > li"));

  function normalize(text) {
    return text.toLowerCase().normalize("NFKD").replace(/[^a-z0-9]+/g, " ").trim();
  }

  const searchable = reports.map(report => normalize(report.textContent + " " + report.dataset.search));

  function filterReports() {
    const terms = normalize(search.value).split(" ").filter(Boolean);
    let visible = 0;
    reports.forEach((report, index) => {
      report.hidden = !terms.every(term => searchable[index].includes(term));
      if (!report.hidden) visible += 1;
    });
    count.textContent = visible + " of " + reports.length + " reports";
    empty.hidden = visible !== 0;
  }

  search.closest(".directory-search").hidden = false;
  search.addEventListener("input", filterReports);
  filterReports();
}());
