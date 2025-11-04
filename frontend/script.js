document.getElementById("submitBtn").addEventListener("click", async () => {
  const consoleVal = document.getElementById("console").value;
  const publisherVal = document.getElementById("publisher").value;
  const developerVal = document.getElementById("developer").value;
  const ratingVal = document.getElementById("rating").value;
  const metaVal = document.getElementById("metacritic").value;

  const data = {
    Console: consoleVal,
    Publisher: publisherVal,
    Developer: developerVal,
    rating: parseFloat(ratingVal),
    metacritic: parseFloat(metaVal)
  };

  const response = await fetch("http://127.0.0.1:5000/predict", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(data)
  });

  const result = await response.json();
  document.getElementById("output").innerHTML =
    `💰 Predicted Total Sales: <strong>${result.predicted_sales}</strong> million units!`;

  // ✨ Sparkle effect
  for (let i = 0; i < 20; i++) {
    const star = document.createElement("div");
    star.classList.add("star");
    star.style.left = Math.random() * window.innerWidth + "px";
    star.style.top = Math.random() * window.innerHeight + "px";
    document.body.appendChild(star);
    setTimeout(() => star.remove(), 1500);
  }
});
