// PawConnect Main JavaScript

document.addEventListener('DOMContentLoaded', () => {
    // Auto-dismiss alerts after 5 seconds
    const alerts = document.querySelectorAll('.alert-dismissible');
    alerts.forEach(alert => {
        setTimeout(() => {
            const bsAlert = bootstrap.Alert.getOrCreateInstance(alert);
            if (bsAlert) bsAlert.close();
        }, 5000);
    });

    // Image preview helper for forms
    const imgInputs = document.querySelectorAll('input[type="file"][data-preview]');
    imgInputs.forEach(input => {
        input.addEventListener('change', (e) => {
            const previewId = input.getAttribute('data-preview');
            const previewEl = document.getElementById(previewId);
            if (!previewEl) return;

            const file = e.target.files[0];
            if (file) {
                const reader = new FileReader();
                reader.onload = (re) => {
                    previewEl.src = re.target.result;
                    previewEl.classList.remove('d-none');
                };
                reader.readAsDataURL(file);
            }
        });
    });

    // Dynamic Filter Submit
    const filterForm = document.getElementById('pet-filter-form');
    if (filterForm) {
        const selects = filterForm.querySelectorAll('select, input[type="radio"]');
        selects.forEach(el => {
            el.addEventListener('change', () => {
                filterForm.submit();
            });
        });
    }
});
