document.addEventListener("DOMContentLoaded", function () {
  var form = document.querySelector("form");
  if (!form) return;

  var button = form.querySelector("button");
  var fields = form.querySelectorAll("input[type='text'], input:not([type]), textarea");

  // Show an error message box above the button
  var message = document.createElement("p");
  message.style.color = "red";
  message.style.textAlign = "center";
  message.style.margin = "8px 0";
  if (button) {
    form.insertBefore(message, button);
  } else {
    form.appendChild(message);
  }

  form.addEventListener("submit", function (event) {
    message.textContent = "";

    // 1. Stop if any box is empty
    for (var i = 0; i < fields.length; i++) {
      if (fields[i].value.trim() === "") {
        event.preventDefault();
        message.textContent = "Please fill in all the fields.";
        fields[i].focus();
        return;
      }
    }

    // 2. Stop if description is too short
    var description = form.querySelector("textarea");
    if (description && description.value.trim().length < 20) {
      event.preventDefault();
      message.textContent = "Job description is too short. Please add more details.";
      description.focus();
      return;
    }

    // 3. Show "Checking..." on the button
    if (button) {
      button.textContent = "Checking...";
      button.disabled = true;
    }
  });
});