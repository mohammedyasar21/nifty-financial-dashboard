async function loadCompanies() {

    try {
        const response = await fetch("http://127.0.0.1:8000/companies");
        const data = await response.json();

        // IMPORTANT: Clear previous data first
        const container = document.getElementById("companies");
        container.innerHTML = "";

        // Build HTML safely
        data.forEach(company => {
            const card = document.createElement("div");
            card.className = "company-card";

            card.innerHTML = `
                <h3>${company.company_name}</h3>
                <p>ID: ${company.id}</p>
            `;

            container.appendChild(card);
        });

    } catch (error) {
        console.error("Error loading companies:", error);
    }
}