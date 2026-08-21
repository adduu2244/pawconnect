// Lost & Found Noticeboard Interactivity
document.addEventListener('DOMContentLoaded', () => {
    // Image preview for lost pet uploads
    const fileInputs = document.querySelectorAll('input[type="file"][name="image"]');
    fileInputs.forEach(input => {
        input.addEventListener('change', function() {
            if (this.files && this.files[0]) {
                const file = this.files[0];
                if (file.size > 10 * 1024 * 1024) {
                    alert('File size exceeds 10MB limit. Please upload a smaller photo.');
                    this.value = '';
                }
            }
        });
    });
});
