document.addEventListener("DOMContentLoaded", function () {

  fetch("http://127.0.0.1:5000/doctors/")
    .then(res => res.json())
    .then(doctors => {

      const container = document.querySelector(".card-container");
      if (!container) return;

      container.innerHTML = "";

      doctors.forEach(d => {
        let color = "gray";
        if (d.status === "Available") color = "green";
        if (d.status === "Not Available") color = "red";
        if (d.status === "On Leave") color = "orange";

        container.innerHTML += `
          <div class="card">
            <h3>${d.name}</h3>
            <p>${d.specialization}</p>
            <p>Time: ${d.timing}</p>
            <span style="color:${color}; font-weight:bold;">
              ${d.status}
            </span>
          </div>
        `;
      });

    })
    .catch(err => console.error(err));

});
