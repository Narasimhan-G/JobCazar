
document.addEventListener("DOMContentLoaded", function () {

    // Highlight the active sidebar navigation item
    const links = document.querySelectorAll(".side-link");

    links.forEach(link => {
        link.addEventListener("click", function () {
            links.forEach(item => item.classList.remove("active"));
            this.classList.add("active");
        });
    });

    fetch('/applications_list/')
    .then(response => {
        if(!response.ok){
            throw new Error("Failed to fetch the Job list");
        }
        return response.json();
        })
    .then(
        data =>{
            console.log(data);//debug
            const tableBody = document.getElementById('applicationstablebody');
            console.log(tableBody);
            data.forEach((app,index) => {
                    const row = document.createElement("tr");
                    row.innerHTML = `
                    <td>${index + 1}</td>
                    <td>${app.company}</td>
                    <td>${app.job_title}</td>
                    <td>${app.location}</td>
                    <td>${app.date}</td>
                    <td>${app.status}</td>
                    <td>${app.jobDescription}</td>
                    <td>${app.url}</td>
                    <td>${app.notes}</td>
                    <td>
                        <button type="button"
                                class="btn-edit"
                                onclick="editApplication(${app.id})">
                                Edit
                        </button>
                    </td>
                    ` ;
                    tableBody.appendChild(row);
               }); 
                  
        })
    .catch(error => {
        console.log("Some issue with the api call :", error);
    });

});
function editApplication(id) {
    fetch(`/applications_list/${id}/edit`)
        .then(response => {
            if (!response.ok) {
                throw new Error("Unable to fetch application details");
            }
            return response.json();
        })
        .then(data => {
            console.log("Application details retrieved:",data);
            document.getElementById('editAppId').value = data.id;
            document.getElementById('editcompany').value = data.company;
            document.getElementById('edittitle').value = data.job_title;
            document.getElementById('editlocation').value = data.location;
            document.getElementById('editdate').value = data.date;
            document.getElementById('editstatus').value = data.status;
            // document.getElementById('editjobdescription').value = data.jobDescription;
            document.getElementById('editurl').value = data.url;
            document.getElementById('editnotes').value = data.notes;

            const modal = new bootstrap.Modal(
                document.getElementById('editApplicationModal')
            );
            modal.show();
        })
        .catch(error => {
            console.error("Error:", error);
        });
};

