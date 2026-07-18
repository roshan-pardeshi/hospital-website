// ================= LOGIN =================
function login() {
    const username = document.getElementById("username").value;
    const password = document.getElementById("password").value;

    fetch("/admin/login", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        credentials: "include",   // ✅ IMPORTANT
        body: JSON.stringify({ username, password })
    })
    .then(res => res.json())
    .then(data => {
        if (data.success) {
            window.location.href = "/dashboard";
        } else {
            alert("Invalid username or password");
        }
    });
}

// ================= LOGOUT =================
function logout() {
    if (confirm("Are you sure you want to logout?")) {
        window.location.href = "/logout";
    }
}

// ================= 🔔 NOTIFICATION SYSTEM =================

let lastNotificationCount = 0;

function checkNewAppointments(){
    fetch("/admin/new_appointments", {
        credentials: "include"   // ✅ IMPORTANT
    })
    .then(res => res.json())
    .then(data => {

        const badge = document.getElementById("notificationCount");
        if(!badge) return;

        if(data.new_count > 0){

            badge.style.display = "inline-block";
            badge.innerText = data.new_count;

            // 🔊 Sound only when new appointment arrives
            if(data.new_count > lastNotificationCount){
                playNotificationSound();
            }

        } else {
            badge.style.display = "none";
        }

        lastNotificationCount = data.new_count;
    })
    .catch(err => console.log("Notification error:", err));
}

function playNotificationSound(){
    const audio = new Audio("/assets/notification.mp3");
    audio.play().catch(() => {});
}

function goToAppointments(){
    fetch("/admin/mark_seen", {
        method: "POST",
        credentials: "include"   // ✅ IMPORTANT
    })
    .then(() => {
        window.location.href = "/appointments";
    });
}

// ================= SHOW ADD DOCTOR FORM =================
function showAddDoctorForm(){
    const form = document.getElementById("addDoctorForm");
    form.style.display = form.style.display === "none" ? "block" : "none";
}

// ================= ADD DOCTOR =================
function addDoctor(){

    const name = document.getElementById("d_name").value;
    const spec = document.getElementById("d_spec").value;
    const phone = document.getElementById("d_phone").value;
    const days = document.getElementById("d_days").value;
    const start = document.getElementById("d_start").value;
    const end = document.getElementById("d_end").value;

    if(!name || !spec || !phone || !days || !start || !end){
        alert("All fields required");
        return;
    }

    fetch("/api/doctors/", {
        method:"POST",
        headers:{ "Content-Type":"application/json" },
        body: JSON.stringify({
            name,
            specialization:spec,
            phone,
            available_days:days,
            start_time:start,
            end_time:end
        })
    })
    .then(res => res.json())
    .then(data => {
        if(data.success){
            alert("Doctor added successfully ✅");
            document.getElementById("addDoctorForm").style.display="none";
            loadDoctors();
        }else{
            alert("Error adding doctor");
        }
    });
}

// ================= LOAD DOCTORS =================
function loadDoctors(){
    fetch("/api/doctors/")
    .then(res => res.json())
    .then(data => {
        const tbody = document.querySelector("#doctorsTable tbody");
        if(!tbody) return;

        tbody.innerHTML = "";

        data.forEach(d => {
            tbody.innerHTML += `
                <tr>
                    <td>${d.id}</td>
                    <td>${d.name}</td>
                    <td>${d.specialization}</td>
                    <td>${d.phone}</td>
                    <td>${d.available_days || "-"}</td>
                    <td>${d.start_time || "-"} - ${d.end_time || "-"}</td>
                    <td>
                        <button onclick="deleteDoctor(${d.id})">Delete</button>
                    </td>
                </tr>
            `;
        });
    });
}

// ================= ADD PATIENT =================
function addPatient(){
    const name = document.getElementById("p_name").value;
    const age = document.getElementById("p_age").value;
    const gender = document.getElementById("p_gender").value;
    const phone = document.getElementById("p_phone").value;

    if(!name || !age || !gender || !phone){
        alert("All fields required");
        return;
    }

    fetch("/api/patients", {
        method:"POST",
        headers:{ "Content-Type":"application/json" },
        body: JSON.stringify({ name, age, gender, phone })
    })
    .then(res => res.json())
    .then(data => {
        if(data.success){
            alert("Patient added");
            loadPatients();
        }
    });
}

// ================= LOAD PATIENTS =================
function loadPatients(){
    fetch("/api/patients")
    .then(res => res.json())
    .then(data => {
        const tbody = document.querySelector("#patientsTable tbody");
        if(!tbody) return;

        tbody.innerHTML = "";

        data.forEach(p => {
            tbody.innerHTML += `
                <tr>
                    <td>${p.id}</td>
                    <td>${p.name}</td>
                    <td>${p.age}</td>
                    <td>${p.gender}</td>
                    <td>${p.phone}</td>
                </tr>
            `;
        });
    });
}
// ================= LOAD PATIENT DROPDOWN =================
function loadPatientsDropdown(){
    fetch("/api/patients")
    .then(res => res.json())
    .then(data => {
        const select = document.getElementById("a_patient");
        if(!select) return;

        select.innerHTML = "<option value=''>Select Patient</option>";

        data.forEach(p => {
            select.innerHTML += `
                <option value="${p.id}">${p.name}</option>
            `;
        });
    });
}

// ================= LOAD DOCTOR DROPDOWN =================
function loadDoctorsDropdown(){
    fetch("/api/doctors/")
    .then(res => res.json())
    .then(data => {
        const select = document.getElementById("a_doctor");
        if(!select) return;

        select.innerHTML = "<option value=''>Select Doctor</option>";

        data.forEach(d => {
            select.innerHTML += `
                <option value="${d.id}">${d.name}</option>
            `;
        });
    });
}
// ================= LOAD APPOINTMENTS =================
function loadAppointments(){
    fetch("/api/appointments")
    .then(res => res.json())
    .then(data => {
        const tbody = document.querySelector("#appointmentsTable tbody");
        if(!tbody) return;

        tbody.innerHTML = "";

        data.forEach(a => {
            const formattedDate = new Date(a.appointment_date).toLocaleString();

            tbody.innerHTML += `
                <tr>
                    <td>${a.id}</td>
                    <td>${a.patient_name}</td>
                    <td>${a.doctor_name}</td>
                    <td>${formattedDate}</td>
                    <td>
                        <span class="status-${a.status.toLowerCase()}">
                            ${a.status}
                        </span>
                        <br><br>
                        <button class="approve" onclick="updateStatus(${a.id}, 'Confirmed')">
                            Confirm
                        </button>
                        <button class="reject" onclick="updateStatus(${a.id}, 'Rejected')">
                            Reject
                        </button>
                    </td>
                </tr>
            `;
        });
    });
}

// ================= DASHBOARD =================
function loadDashboard(){
    fetch("/api/dashboard")
    .then(res => res.json())
    .then(data => {
        if(!data) return;

        document.getElementById("d_count").innerText = data.doctors;
        document.getElementById("p_count").innerText = data.patients;
        document.getElementById("a_count").innerText = data.appointments;
        document.getElementById("t_count").innerText = data.today;
    });
}
// ================= ADD APPOINTMENT =================
function addAppointment(){

    const patient_id = document.getElementById("a_patient").value;
    const doctor_id = document.getElementById("a_doctor").value;
    const appointment_date = document.getElementById("a_date").value;
    const status = document.getElementById("a_status").value;

    if(!patient_id || !doctor_id || !appointment_date){
        alert("Please select patient, doctor and date");
        return;
    }

    fetch("/api/appointments/", {
        method:"POST",
        headers:{ "Content-Type":"application/json" },
        body: JSON.stringify({
            patient_id: patient_id,
            doctor_id: doctor_id,
            appointment_date: appointment_date,
            status: status
        })
    })
    .then(res => res.json())
    .then(data => {
        if(data.success){
            alert("Appointment Added ✅");
            loadAppointments();

            // reset form
            document.getElementById("a_patient").value="";
            document.getElementById("a_doctor").value="";
            document.getElementById("a_date").value="";
        }else{
            alert("Failed to add appointment");
        }
    })
    .catch(err=>{
        console.error(err);
        alert("Server error");
    });
}

// ================= AUTO LOAD =================
document.addEventListener("DOMContentLoaded", () => {

    loadDoctors();
    loadPatients();
    loadAppointments();
    loadDashboard();
    loadPatientsDropdown();   // ✅ ADD THIS
    loadDoctorsDropdown();    // ✅ ADD THIS

    checkNewAppointments();
    setInterval(checkNewAppointments, 5000);

    if(window.location.pathname === "/appointments"){
        fetch("/admin/mark_seen", {
            method:"POST",
            credentials:"include"   // ✅ IMPORTANT
        });
    }

});

function updateStatus(id, status){

    fetch(`/api/appointments/admin/update/${id}`,  {
        method:"PUT",
        headers:{ "Content-Type":"application/json" },
        credentials:"include",
        body: JSON.stringify({ status })
    })
    .then(res=>res.json())
    .then(data=>{
        if(data.success){
            alert("Status Updated ✅");
            loadAppointments();
        }
    });
}