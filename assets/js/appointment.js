document.addEventListener("DOMContentLoaded", function () {

    const form = document.querySelector(".appointment-form");
    if (!form) return;

    // ================================
    // 🔹 LOAD DOCTORS DROPDOWN
    // ================================
    fetch("/api/doctors/")
        .then(res => res.json())
        .then(doctors => {

            const select = document.getElementById("doctor_id");
            select.innerHTML = '<option value="">-- Select Doctor --</option>';

            doctors.forEach(d => {
                const opt = document.createElement("option");
                opt.value = d.id;
                opt.textContent = d.name + " (" + d.specialization + ")";
                select.appendChild(opt);
            });

        })
        .catch(err => {
            console.error("Doctor Load Error:", err);
        });


    // ================================
    // 🔹 SUBMIT PUBLIC APPOINTMENT
    // ================================
    form.addEventListener("submit", function (e) {
        e.preventDefault();

        const data = {
            patient_name: document.getElementById("patient_name").value,
            patient_email: document.getElementById("email").value,      // ✅ Added
            doctor_id: document.getElementById("doctor_id").value,
            appointment_date: document.getElementById("date").value,
            age: document.getElementById("age").value,                 // ✅ Added
            gender: document.getElementById("gender").value            // ✅ Added
        };

        // 🔎 Debug Check (optional)
        console.log("Sending Data:", data);

        fetch("/api/appointments/public", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(data)
        })
        .then(res => res.json())
        .then(result => {

            if (result.success) {

                alert(
                    "Appointment Booked Successfully! ✅\n\n" +
                    "Your Appointment ID: " + result.appointment_id +
                    "\n\nUse this ID to track status."
                );

                form.reset();

            } else {
                alert(result.message || "Error booking appointment");
            }

        })
        .catch(err => {
            alert("Server error while booking appointment");
            console.error(err);
        });
    });

});