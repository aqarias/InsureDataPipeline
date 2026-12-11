
async function loadDashboard() {
    try {
        const response = await fetch("/api/dashboard-data");
        const data = await response.json();

        document.getElementById("totalClaims").textContent =
            data.total_claims.toLocaleString();

        document.getElementById("totalAmount").textContent =
            "₹" + data.total_amount.toLocaleString("en-IN");

        document.getElementById("totalCustomers").textContent =
            data.total_customers.toLocaleString();

        document.getElementById("averageClaim").textContent =
            "₹" + data.average_claim.toLocaleString("en-IN", {
                maximumFractionDigits: 0
            });

        new Chart(document.getElementById("policyChart"), {
            type: "doughnut",
            data: {
                labels: data.policy_labels,
                datasets: [{
                    data: data.policy_values,
                    backgroundColor: [
                        "#2563eb",
                        "#06b6d4",
                        "#8b5cf6",
                        "#f59e0b",
                        "#10b981"
                    ]
                }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: true
            }
        });

        new Chart(document.getElementById("cityChart"), {
            type: "bar",
            data: {
                labels: data.city_labels,
                datasets: [{
                    label: "Claim Amount",
                    data: data.city_values,
                    backgroundColor: "#2563eb",
                    borderRadius: 6
                }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: true,
                scales: {
                    y: {
                        beginAtZero: true
                    }
                }
            }
        });

    } catch (error) {
        console.error("Dashboard loading error:", error);
    }
}

loadDashboard();
