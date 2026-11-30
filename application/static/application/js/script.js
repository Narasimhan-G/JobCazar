
document.addEventListener("DOMContentLoaded", function () {

    // Highlight the active sidebar navigation item
    const links = document.querySelectorAll(".side-link");

    links.forEach(link => {
        link.addEventListener("click", function () {
            links.forEach(item => item.classList.remove("active"));
            this.classList.add("active");
        });
    });

});
