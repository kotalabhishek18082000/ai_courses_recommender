function getRecommendation() {
    const category = document.getElementById("category").value;
    const knowledge = document.getElementById("knowledge").value;
    const goal = document.getElementById("goal").value;

    if (!category || !knowledge || !goal) {
        alert("Please select Category, Knowledge Level and Goal");
        return;
    }

    fetch("/recommend", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({
            category: category,
            knowledge: knowledge,
            goal: goal
        })
    })
    .then(response => response.json())
    .then(data => {
        console.log("Recommended courses:", data);

        const container = document.getElementById("courseSelectionForm");
        container.innerHTML = "";

        if (data.length === 0) {
            container.innerHTML = "<p>No courses found.</p>";
            return;
        }

        data.forEach(course => {
            const div = document.createElement("div");
            div.style.marginBottom = "8px";
            div.style.padding = "8px";
            div.style.border = "1px solid #ccc";
            div.style.borderRadius = "5px";
            div.style.cursor = "pointer";

            div.innerHTML = `
                <strong>${course.title}</strong><br>
                <small style="color:blue;">Click to watch video</small>
            `;

            // 🔥 CLICK → OPEN VIDEO URL
            div.onclick = () => {
                window.open(course.video, "_blank");
            };

            container.appendChild(div);
        });
    })
    .catch(error => {
        console.error("Error:", error);
    });
}
