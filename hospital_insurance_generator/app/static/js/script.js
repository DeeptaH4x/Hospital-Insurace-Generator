// You can expand this later for validation or alerts
document.addEventListener("DOMContentLoaded", function () {
    const form = document.querySelector("form");
    if (form) {
        form.addEventListener("submit", function () {
            alert("Claim submitted successfully!");
        });
    }
});
