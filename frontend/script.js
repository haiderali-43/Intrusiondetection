async function detect() {
    const payload = {
        data: {
            dur: Number(document.getElementById("dur").value),
            proto: document.getElementById("proto").value,
            service: document.getElementById("service").value,
            state: document.getElementById("state").value,
            spkts: Number(document.getElementById("spkts").value),
            dpkts: Number(document.getElementById("dpkts").value),
            sbytes: Number(document.getElementById("sbytes").value),
            dbytes: Number(document.getElementById("dbytes").value)
        }
    };

    const res = await fetch("http://127.0.0.1:8000/predict", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(payload)
    });

    const data = await res.json();
    document.getElementById("result").innerText =
        `${data.result} (Confidence: ${data.confidence})`;
}
