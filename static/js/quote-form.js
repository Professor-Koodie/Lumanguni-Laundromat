(() => {
  const form = document.getElementById("quote-form");
  if (!form) return;

  const formCard = form.closest(".card");
  const confirmation = document.getElementById("quote-confirmation");
  const alert = document.getElementById("quote-alert");
  const servicesContainer = document.getElementById("service-options");
  const servicesSection = servicesContainer.closest(".col-12");
  const servicesFeedback = servicesSection.querySelector(".invalid-feedback");

  function setFieldError(name, message) {
    const field = form.elements.namedItem(name);
    field.classList.toggle("is-invalid", Boolean(message));
    field.parentElement.querySelector(".invalid-feedback").textContent = message;
  }

  function setServicesError(message) {
    servicesContainer.classList.toggle("is-invalid", Boolean(message));
    servicesFeedback.textContent = message;
  }

  form.addEventListener("submit", (event) => {
    event.preventDefault();

    const name = form.elements.namedItem("name").value.trim();
    const phone = form.elements.namedItem("phone").value.trim();
    const email = form.elements.namedItem("email").value.trim();
    const quantity = form.elements.namedItem("quantity").value.trim();
    const pickupTime = form.elements.namedItem("pickup_time").value.trim();
    const notes = form.elements.namedItem("notes").value.trim();
    const selectedServices = Array.from(
      form.querySelectorAll('input[name="services"]:checked'),
    );

    const errors = {
      name: name.length < 2 || name.length > 80 ? "Please enter your full name." : "",
      phone: /^\+?[0-9 ()-]{9,18}$/.test(phone)
        ? ""
        : "Please enter a valid phone or WhatsApp number.",
      email:
        email.length <= 120 && /^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(email)
          ? ""
          : "Please enter a valid email address.",
      services: selectedServices.length
        ? ""
        : "Please select at least one service.",
      quantity:
        quantity.length > 0 && quantity.length <= 60
          ? ""
          : "Please enter an estimated weight (kg) or item quantity.",
      pickup_time: !pickupTime
        ? "Please choose a drop-off/pickup time."
        : !/^([01]\d|2[0-3]):[0-5]\d$/.test(pickupTime)
          ? "Please enter the time as HH:MM (e.g. 09:30)."
          : pickupTime < "08:30" || pickupTime > "18:00"
            ? "Please choose a time between 08:30 AM and 18:00 PM."
            : "",
      notes:
        notes.length <= 800 ? "" : "Notes must be under 800 characters.",
    };

    setFieldError("name", errors.name);
    setFieldError("phone", errors.phone);
    setFieldError("email", errors.email);
    setServicesError(errors.services);
    setFieldError("quantity", errors.quantity);
    setFieldError("pickup_time", errors.pickup_time);
    setFieldError("notes", errors.notes);

    if (Object.values(errors).some(Boolean)) {
      alert.classList.remove("d-none");
      return;
    }

    const emailBody = [
      `Name: ${name}`,
      `Phone / WhatsApp: ${phone}`,
      `Email: ${email}`,
      `Services: ${selectedServices.map((service) => service.value).join(", ")}`,
      `Quantity: ${quantity}`,
      `Preferred drop-off/pickup time: ${pickupTime}`,
      `Notes: ${notes || "None"}`,
    ].join("\r\n");
    const emailLink =
      `mailto:mafusenzo7@gmail.com?subject=${encodeURIComponent(`Laundry quotation request from ${name}`)}` +
      `&body=${encodeURIComponent(emailBody)}`;

    alert.classList.add("d-none");
    document.getElementById("confirmation-name").textContent = name;
    document.getElementById("confirmation-services").textContent =
      selectedServices.map((service) => service.value).join(", ");
    document.getElementById("confirmation-quantity").textContent = quantity;
    document.getElementById("confirmation-time").textContent = pickupTime;

    formCard.classList.add("d-none");
    confirmation.classList.remove("d-none");
    confirmation.scrollIntoView({ behavior: "smooth", block: "start" });
    window.location.href = emailLink;
  });
})();
