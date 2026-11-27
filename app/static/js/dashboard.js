function showDeploymentForm() {
    const form = document.getElementById("deployment-form");

    form.style.display =
        form.style.display === "none" ? "flex" : "none";
}


const deploymentForm = document.getElementById("deployment-form");

deploymentForm.addEventListener("submit", async function(event) {

    event.preventDefault();

    const formData = new FormData(deploymentForm);

    const data = {
        project_name: formData.get("project_name"),
        environment: formData.get("environment"),
        version: formData.get("version")
    };

    try {

        const response = await fetch("/api/deployments/", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(data)
        });

        const result = await response.json();

        if (!response.ok) {
            alert(result.error || "Deployment creation failed");
            return;
        }

        alert("Deployment created successfully!");

        window.location.reload();

    } catch (error) {

        alert("Server connection failed.");

        console.error(error);
    }

});


async function deleteDeployment(id) {

    if (!confirm("Are you sure you want to delete this deployment?")) {
        return;
    }

    try {

        const response = await fetch(`/api/deployments/${id}`, {
            method: "DELETE"
        });

        const result = await response.json();

        if (!response.ok) {
            alert(result.error || "Delete failed");
            return;
        }

        window.location.reload();

    } catch (error) {

        alert("Server connection failed.");
        console.error(error);

    }
}

async function updateDeployment(id, status) {

    if (!status) {
        return;
    }

    try {

        const response = await fetch(`/api/deployments/${id}`, {
            method: "PUT",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                status: status
            })
        });

        const result = await response.json();

        if (!response.ok) {
            alert(result.error || "Status update failed");
            return;
        }

        alert("Deployment status updated successfully!");

        window.location.reload();

    } catch (error) {

        console.error(error);
        alert("Server connection failed.");

    }
}
