// =====================================
// StyleMatch AI
// script.js
// =====================================

const fileInput = document.getElementById("shirt");
const preview = document.getElementById("preview");
const uploadLabel = document.querySelector("label");
const uploadForm = document.querySelector("form");
const submitButton = document.querySelector("button");

// --------------------------
// Image Preview
// --------------------------

fileInput.addEventListener("change", function () {

    const file = this.files[0];

    if (!file) return;

    // Image Validation
    if (!file.type.startsWith("image/")) {

        alert("Please select a valid image.");

        this.value = "";

        return;

    }

    // Maximum Size 5MB
    if (file.size > 5 * 1024 * 1024) {

        alert("Image size should be less than 5 MB.");

        this.value = "";

        return;

    }

    preview.src = URL.createObjectURL(file);

    preview.style.display = "block";

    uploadLabel.innerHTML = "✅ " + file.name;

});

// --------------------------
// Drag & Drop
// --------------------------

uploadLabel.addEventListener("dragover", function(e){

    e.preventDefault();

    uploadLabel.style.background="#1e40af";

});

uploadLabel.addEventListener("dragleave", function(){

    uploadLabel.style.background="#2563eb";

});

uploadLabel.addEventListener("drop", function(e){

    e.preventDefault();

    uploadLabel.style.background="#2563eb";

    fileInput.files = e.dataTransfer.files;

    fileInput.dispatchEvent(new Event("change"));

});

// --------------------------
// Loading Button
// --------------------------

uploadForm.addEventListener("submit", function(e){

    if(fileInput.files.length===0){

        e.preventDefault();

        alert("Please upload a shirt image.");

        return;

    }

    submitButton.innerHTML="🔍 Detecting Shirt Color...";

    submitButton.disabled=true;

});

// --------------------------
// Smooth Button Animation
// --------------------------

submitButton.addEventListener("mouseover",function(){

    submitButton.style.transform="scale(1.03)";

});

submitButton.addEventListener("mouseout",function(){

    submitButton.style.transform="scale(1)";

});