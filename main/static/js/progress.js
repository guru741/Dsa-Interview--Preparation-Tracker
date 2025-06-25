const topics = [
  { name: "Binary Tree", solved: 27, total: 177 },
  { name: "Dynamic Programming", solved: 49, total: 132 },
  { name: "Graphs", solved: 12, total: 55 },
  { name: "Greedy", solved: 34, total: 91 },
  { name: "Stack", solved: 20, total: 60 },
  { name: "DP", solved: 42, total: 101 },
  { name: "Linked List", solved: 31, total: 88 },
  { name: "Array", solved: 65, total: 120 },
  { name: "Hash Table", solved: 18, total: 60 },
  { name: "Queue", solved: 22, total: 70 }
];

const container = document.getElementById("bubbleContainer");

topics.forEach((topic) => {
  const bubble = document.createElement("div");
  bubble.className = "bubble";
  const size = 60 + topic.solved;
  bubble.style.width = `${size}px`;
  bubble.style.height = `${size}px`;
  bubble.style.left = `${Math.random() * 90}%`;
  bubble.style.top = `${Math.random() * 75}%`;
  bubble.style.animationDelay = `${Math.random() * 5}s`;
  bubble.innerHTML = `${topic.name}<br>${topic.solved} / ${topic.total}`;
  container.appendChild(bubble);
});
