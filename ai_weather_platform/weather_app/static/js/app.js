document.addEventListener('DOMContentLoaded', function () {
    const buttons = document.querySelectorAll('.btn-outline-light');
    buttons.forEach(button => {
        button.addEventListener('click', function (event) {
            event.preventDefault();
            const city = this.textContent.trim();
            const cityInput = document.querySelector('[name="city_name"]');
            if (cityInput) {
                cityInput.value = city;
                cityInput.form.submit();
            }
        });
    });
});
