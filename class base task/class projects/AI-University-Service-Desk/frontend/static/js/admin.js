const API_URL = window.location.origin;

const adminUser = JSON.parse(localStorage.getItem("studentUser") || "null");

async function loadAdminDashboard() {
    if (!adminUser || adminUser.role !== "admin") {
        window.location.href = "/";
        return;
    }

    try {
        const response = await fetch(`${API_URL}/admin/dashboard`);

        if (!response.ok) {
            throw new Error("Dashboard data could not be loaded.");
        }

        const data = await response.json();

        document.getElementById("totalStudents").textContent =
            data.total_students ?? 0;

        document.getElementById("totalComplaints").textContent =
            data.total_complaints ?? 0;

        document.getElementById("totalBookings").textContent =
            data.total_bookings ?? 0;

        document.getElementById("totalRooms").textContent =
            data.total_rooms ?? 0;

        loadComplaints();

    } catch (error) {
        console.error("Admin dashboard error:", error);
    }
}

async function loadComplaints() {
    const table = document.getElementById("complaintsTable");

    try {
        const response = await fetch(`${API_URL}/admin/complaints`);

        if (!response.ok) {
            throw new Error("Complaints could not be loaded.");
        }

        const complaints = await response.json();

        table.replaceChildren();

        complaints.forEach((complaint) => {
            const row = document.createElement("tr");

            const values = [
                complaint.id,
                complaint.user_id,
                complaint.title,
                complaint.status
            ];

            values.forEach((value) => {
                const cell = document.createElement("td");
                cell.textContent = value ?? "";
                row.appendChild(cell);
            });

            const actionCell = document.createElement("td");
            const select = document.createElement("select");

            ["open", "in_progress", "resolved"].forEach((status) => {
                const option = document.createElement("option");
                option.value = status;
                option.textContent = status;
                option.selected = complaint.status === status;
                select.appendChild(option);
            });

            const button = document.createElement("button");
            button.textContent = "Update";

            button.addEventListener("click", async () => {
                await updateComplaintStatus(complaint.id, select.value);
            });

            actionCell.append(select, button);
            row.appendChild(actionCell);
            table.appendChild(row);
        });

    } catch (error) {
        console.error("Complaints loading error:", error);
    }
}

async function updateComplaintStatus(ticketId, status) {
    try {
        const response = await fetch(
            `${API_URL}/admin/complaints/${ticketId}/status`,
            {
                method: "PATCH",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify({
                    status: status,
                    updated_by: adminUser.id
                })
            }
        );

        if (!response.ok) {
            throw new Error("Status update failed.");
        }

        await loadComplaints();
        await loadAdminDashboard();

    } catch (error) {
        alert(error.message);
    }
}

const uploadForm = document.getElementById("documentUploadForm");

if (uploadForm) {
    uploadForm.addEventListener("submit", async (event) => {
        event.preventDefault();

        const fileInput = document.getElementById("documentFile");
        const message = document.getElementById("uploadMessage");

        if (!fileInput.files.length) return;

        const formData = new FormData();
        formData.append("file", fileInput.files[0]);

        try {
            const response = await fetch(`${API_URL}/documents/upload`, {
                method: "POST",
                body: formData
            });

            const data = await response.json();

            if (!response.ok) {
                throw new Error(data.detail || "Upload failed.");
            }

            message.textContent = "Document uploaded successfully.";
            fileInput.value = "";

        } catch (error) {
            message.textContent = error.message;
        }
    });
}

const adminLogoutBtn = document.getElementById("adminLogoutBtn");

if (adminLogoutBtn) {
    adminLogoutBtn.addEventListener("click", () => {
        localStorage.removeItem("studentUser");
        window.location.href = "/";
    });
}

if (document.getElementById("complaintsTable")) {
    loadAdminDashboard();
}