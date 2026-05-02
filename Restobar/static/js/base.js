document.addEventListener('DOMContentLoaded', () => {
    // Add any global interactive logic here.
    
    // Example: Simple micro-interactions for elements like glass-cards if needed globally.
    document.querySelectorAll('.glass-card').forEach(card => {
        card.addEventListener('click', function(e) {
            if (!e.target.closest('.btn, .btn-outline, a, button')) {
                this.style.transform = 'scale(0.99)';
                setTimeout(() => {
                    this.style.transform = '';
                }, 150);
            }
        });
    });
});
