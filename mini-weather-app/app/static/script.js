async function sendStats() {
    const temps = document.getElementById("tempList").value.split(",").map(Number);

    const response = await fetch("/stats", {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({temperatures: temps})
    });

    document.getElementById("statsResult").textContent = await response.text();
}

async function convert() {
    const value = parseFloat(document.getElementById("value").value);
    const unit = document.getElementById("unit").value;

    const response = await fetch("/convert", {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({value: value, to_unit: unit})
    });

    document.getElementById("convertResult").textContent = await response.text();
}

async function predict() {
    const temp = document.getElementById("predictTemp").value;

    const response = await fetch(`/predict-weather?temp=${temp}`);
    document.getElementById("predictResult").textContent = await response.text();
}