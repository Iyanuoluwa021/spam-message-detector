const toggle = document.getElementById('darkModeToggle');
toggle.addEventListener('click', () => {
    document.body.classList.toggle('dark-mode');
    if (document.body.classList.contains('dark-mode')) {
        toggle.innerHTML = '<i class="fas fa-sun"></i> Light Mode';
    } else {
        toggle.innerHTML = '<i class="fas fa-moon"></i> Dark Mode';
    }
});