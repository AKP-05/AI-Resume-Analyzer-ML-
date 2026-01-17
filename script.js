function analyze() {
    fetch("http://127.0.0.1:5000/analyze_resume", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
            name: document.getElementById("name").value,
            email: document.getElementById("email").value,
            skills: document.getElementById("skills").value,
            education: document.getElementById("education").value,
            projects: document.getElementById("projects").value
        })
    })
    .then(res => res.json())
    .then(data => {
        document.getElementById("output").innerText = data.resume;
    });
}