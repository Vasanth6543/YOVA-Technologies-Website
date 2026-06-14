/* =====================================
   YOVA TECHNOLOGIES JAVASCRIPT
===================================== */

// Website loaded animation
document.addEventListener("DOMContentLoaded", function () {
    document.body.style.opacity = "0";

    setTimeout(() => {
        document.body.style.transition = "opacity 1s ease";
        document.body.style.opacity = "1";
    }, 100);
});


// ===============================
// Navbar shadow effect on scroll
// ===============================

window.addEventListener("scroll", function () {

    const header = document.querySelector("header");

    if (window.scrollY > 50) {
        header.style.boxShadow =
            "0 5px 15px rgba(0,0,0,0.15)";
    } else {
        header.style.boxShadow =
            "0 3px 10px rgba(0,0,0,0.1)";
    }

});


// ===============================
// Service cards animation
// ===============================

const cards = document.querySelectorAll(".service-card");

const observer = new IntersectionObserver((entries) => {

    entries.forEach(entry => {

        if (entry.isIntersecting) {

            entry.target.style.opacity = "1";
            entry.target.style.transform =
                "translateY(0)";
        }

    });

}, {
    threshold: 0.2
});


cards.forEach(card => {

    card.style.opacity = "0";
    card.style.transform =
        "translateY(50px)";

    card.style.transition =
        "all 0.6s ease";

    observer.observe(card);

});


// ===============================
// FAQ Toggle Effect
// ===============================

const faqBoxes = document.querySelectorAll(".faq-box");

faqBoxes.forEach(box => {

    const answer = box.querySelector("p");

    answer.style.display = "none";

    box.style.cursor = "pointer";

    box.addEventListener("click", function () {

        if (answer.style.display === "block") {
            answer.style.display = "none";
        } else {
            answer.style.display = "block";
        }

    });

});


// ===============================
// Button click animation
// ===============================

const buttons = document.querySelectorAll(".btn");

buttons.forEach(button => {

    button.addEventListener("click", function () {

        button.style.transform =
            "scale(0.95)";

        setTimeout(() => {
            button.style.transform =
                "scale(1)";
        }, 150);

    });

});


// ===============================
// Contact form validation message
// ===============================

const form = document.querySelector(".contact-form");

form.addEventListener("submit", function(event) {

    event.preventDefault();

    alert(
        "Thank you for contacting YOVA Technologies. We will get back to you soon!"
    );

    form.reset();

});


// ===============================
// Console message
// ===============================
~
console.log(
    "YOVA Technologies Website Loaded Successfully!"~