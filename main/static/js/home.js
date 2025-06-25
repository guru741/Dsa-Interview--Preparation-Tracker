// Update progress stats
let totalTopics = topicData.length;
let totalSolved = 0;
let totalQuestions = 0;

topicData.forEach(topic => {
  totalSolved += topic.solved;
  totalQuestions += topic.total;
});

const accuracy = totalQuestions > 0 ? ((totalSolved / totalQuestions) * 100).toFixed(1) : 0;
document.getElementById("topic-count").innerText = totalTopics;
document.getElementById("total-solved").innerText = totalSolved;
document.getElementById("total-questions").innerText = totalQuestions;
document.getElementById("accuracy").innerText = accuracy + "%";

// Daily tip logic
const tips = [
  "Solve at least one problem daily to build momentum—consistency is key.",
  "Focus on understanding the logic, not just getting the correct output.",
  "Always start with brute force, then optimize—it helps build clarity.",
  "Read editorials only after giving your best effort on a problem.",
  "Debugging is part of learning—don’t skip the process.",
  "Master basics of arrays, strings, and recursion before jumping to advanced topics.",
  "Revisit previously solved problems to reinforce learning and improve speed.",
  "Use pen and paper to dry run complex algorithms—it enhances comprehension.",
  "Group problems by topic (e.g., sliding window, binary search) and solve them in sets.",
  "Learn time and space complexities—it makes your solutions efficient and interview-ready."
];
const today = new Date();
const tipIndex = today.getDate() % tips.length;
document.getElementById("daily-tip").innerText = tips[tipIndex];

// Question search logic
const searchInput = document.getElementById("search-bar");
const questionList = document.getElementById("question-list");

searchInput.addEventListener("input", () => {
  const query = searchInput.value.toLowerCase().trim();
  questionList.innerHTML = "";

  if (query === "") {
    questionList.style.display = "none";
    return;
  }

  const filtered = allQuestions.filter(q => q.toLowerCase().includes(query));

  if (filtered.length > 0) {
    filtered.forEach(q => {
      const li = document.createElement("li");
      const link = document.createElement("a");
      const slug = q.toLowerCase().replace(/\s+/g, "-").replace(/[^\w-]+/g, "");
      link.href = `/code_editor/${slug}/`;  // ✅ fixed path to match Django route
      link.textContent = q;
      li.appendChild(link);
      questionList.appendChild(li);
    });
  } else {
    const li = document.createElement("li");
    li.textContent = "No matching questions found.";
    questionList.appendChild(li);
  }

  questionList.style.display = "block";
});
