async function uploadSingle() {
const api = document.getElementById("apiBaseUrl").value.trim();
const key = document.getElementById("apiKey").value.trim();
const file = document.getElementById("singleFile").files[0];
const resultBox = document.getElementById("singleResult");

if (!file || !api) {
alert("API URL & file required");
return;
}

const formData = new FormData();
formData.append("file", file);

resultBox.textContent = "Processing...";

const response = await fetch(`${api}/extract/`, {
method: "POST",
headers: { "x-api-key": key },
body: formData
});

const data = await response.json();
resultBox.textContent = JSON.stringify(data, null, 2);
}

async function uploadBatch() {
const api = document.getElementById("apiBaseUrl").value.trim();
const key = document.getElementById("apiKey").value.trim();
const files = document.getElementById("batchFiles").files;
const resultBox = document.getElementById("batchResult");

if (!files.length || !api) {
alert("API URL & files required");
return;
}

const formData = new FormData();
for (let file of files) {
formData.append("files", file);
}

resultBox.textContent = "Processing...";

const response = await fetch(`${api}/extract/batch`, {
method: "POST",
headers: { "x-api-key": key },
body: formData
});

const data = await response.json();
resultBox.textContent = JSON.stringify(data, null, 2);
}
