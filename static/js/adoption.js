// Adoption Form Validation
document.addEventListener('DOMContentLoaded', () => {
    const form = document.getElementById('adoptionForm');
    if (!form) return;

    form.addEventListener('submit', (e) => {
        const reason = form.querySelector('textarea[name="reason"]').value.trim();
        const phone = form.querySelector('input[name="phone"]').value.trim();

        if (reason.length < 15) {
            e.preventDefault();
            alert('Please provide a slightly more detailed reason for adopting (at least 15 characters).');
            return;
        }

        if (phone.length < 8) {
            e.preventDefault();
            alert('Please enter a valid phone number.');
            return;
        }
    });
});
