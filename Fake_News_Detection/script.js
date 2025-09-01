function checkFakeNews() {
  const text = document.getElementById("newsText").value;
  const resultDiv = document.getElementById("result");

  if (!text.trim()) {
    resultDiv.textContent = "Please enter some news content.";
    resultDiv.style.color = "red";
    return;
  }

  fetch("http://yourdomain.com/predict", {
    method: "POST",
    headers: {
      "Content-Type": "application/json"
    },
    body: JSON.stringify({ text: text })
  })
  .then(response => response.json())
  .then(data => {
    resultDiv.textContent = `Result: ${data.prediction}`;
    resultDiv.style.color = data.prediction === "Fake News" ? "red" : "green";
  })
  .catch(error => {
    resultDiv.textContent = "Error: Unable to connect to the server.";
    resultDiv.style.color = "red";
    console.error("Error:", error);
  });
}
