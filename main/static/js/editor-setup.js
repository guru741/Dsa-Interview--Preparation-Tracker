import {
  createEditor,
  getCode,
  setLanguage,
} from "https://cdn.jsdelivr.net/gh/openai-integrations/dsa-code-editor@latest/editor-setup.js";

document.addEventListener("DOMContentLoaded", async () => {
  const editorElement = document.getElementById("editor");
  const leftPanel = document.getElementById("description-panel");
  const rightPanel = document.getElementById("editor-panel");
  const resizer = document.getElementById("resizer");

  if (!editorElement) {
    console.error("Editor container not found!");
    return;
  }

  // Create editor
  const editor = await createEditor(editorElement, {
    language: "python",
    code: "# Write your code here\n",
  });

  // Language change
  document.getElementById("language-select").addEventListener("change", (e) => {
    setLanguage(editor, e.target.value);
  });

  // Run code
  document.getElementById("run-btn").addEventListener("click", () => {
    alert("Running:\n" + getCode(editor));
  });

  // Save code
  document.getElementById("save-btn").addEventListener("click", async () => {
    const response = await fetch("/api/save_code/", {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
        "X-CSRFToken": window.csrfToken,
      },
      body: JSON.stringify({
        title: window.editorTitle,
        language: document.getElementById("language-select").value,
        code: getCode(editor),
      }),
    });

    const data = await response.json();
    alert(data.status === "success" ? "Saved!" : "Save failed.");
  });

  // Submit code
  document.getElementById("submit-btn").addEventListener("click", () => {
    alert("Submitted:\n" + getCode(editor));
  });

  // Resizing logic
  let isResizing = false;
  resizer.addEventListener("mousedown", function (e) {
    isResizing = true;
    document.body.style.cursor = "col-resize";
  });

  document.addEventListener("mousemove", function (e) {
    if (!isResizing) return;
    const offsetLeft = e.clientX;
    const containerWidth = resizer.parentNode.getBoundingClientRect().width;
    const minWidth = 200;
    const maxWidth = containerWidth - 300;
    const newLeftWidth = Math.min(Math.max(offsetLeft, minWidth), maxWidth);

    leftPanel.style.width = `${newLeftWidth}px`;
    rightPanel.style.width = `calc(100% - ${newLeftWidth + 5}px)`;
  });

  document.addEventListener("mouseup", function () {
    isResizing = false;
    document.body.style.cursor = "default";
  });
});

document.addEventListener("DOMContentLoaded", () => {
  const showMoreBtn = document.getElementById("show-more-btn");
  const relatedList = document.getElementById("related-list");

  if (showMoreBtn) {
    showMoreBtn.addEventListener("click", () => {
      fetch(`/get_all_related/?title=${encodeURIComponent(window.editorTitle)}`)
        .then((res) => res.json())
        .then((data) => {
          relatedList.innerHTML = "";
          data.questions.forEach((q) => {
            const li = document.createElement("li");
            const a = document.createElement("a");
            a.href = `https://leetcode.com/problems/${q.titleSlug}/`;
            a.target = "_blank";
            a.style.color = "#61dafb";
            a.textContent = q.title;
            li.appendChild(a);
            relatedList.appendChild(li);
          });
          showMoreBtn.remove(); // Remove the button
        });
    });
  }
});
