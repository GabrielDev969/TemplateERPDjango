// Auto-dismiss flash messages after 5 seconds
document.addEventListener('DOMContentLoaded', function () {
    const msgs = document.getElementById('messages');
    if (!msgs) return;

    setTimeout(function () {
        msgs.style.transition = 'opacity 0.5s ease-out';
        msgs.style.opacity = '0';
        setTimeout(() => msgs.remove(), 500);
    }, 5000);
});

// Re-apply auto-dismiss after HTMX swaps new messages into the DOM
document.body.addEventListener('htmx:afterSettle', function () {
    const msgs = document.getElementById('messages');
    if (!msgs) return;

    setTimeout(function () {
        msgs.style.transition = 'opacity 0.5s ease-out';
        msgs.style.opacity = '0';
        setTimeout(() => msgs.remove(), 500);
    }, 5000);
});
