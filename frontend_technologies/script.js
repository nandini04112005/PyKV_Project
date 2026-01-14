const BASE_URL = "http://127.0.0.1:8000";

function showResult(data) {
  document.getElementById("result").textContent =
    JSON.stringify(data, null, 2);
}

async function setValue() {
  const key = document.getElementById("keyInput").value;
  const value = document.getElementById("valueInput").value;

  if (!key || !value) {
    alert("Please enter both key and value");
    return;
  }

  try {
    const res = await fetch(`${BASE_URL}/set`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ key, value })
    });
    const data = await res.json();
    showResult(data);
  } catch (err) {
    showResult({ error: err.message });
  }
}

async function getValue() {
  const key = document.getElementById("keyInput").value;
  if (!key) {
    alert("Please enter key");
    return;
  }

  try {
    const res = await fetch(`${BASE_URL}/get/${key}`);
    const data = await res.json();
    showResult(data);
  } catch (err) {
    showResult({ error: err.message });
  }
}

async function deleteValue() {
  const key = document.getElementById("keyInput").value;
  if (!key) {
    alert("Please enter key");
    return;
  }

  try {
    const res = await fetch(`${BASE_URL}/delete/${key}`, {
      method: "DELETE"
    });
    const data = await res.json();
    showResult(data);
  } catch (err) {
    showResult({ error: err.message });
  }
}

async function getAll() {
  try {
    const res = await fetch(`${BASE_URL}/getall`);
    const data = await res.json();
    showResult(data);
  } catch (err) {
    showResult({ error: err.message });
  }
}
