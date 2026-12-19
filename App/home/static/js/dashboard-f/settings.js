// static/js/dashboard-f/settings.js
// Settings tab module — uses event delegation for reliable binding regardless of tab visibility.

function showToast(message) {
    const toast = document.getElementById('toast');
    const toastMessage = document.getElementById('toastMessage');
    if (!toast || !toastMessage) {
        alert(message);
        return;
    }
    toastMessage.textContent = message;
    toast.classList.remove('hidden');
    setTimeout(() => {
        toast.classList.add('hidden');
    }, 3000);
}

function applyTheme(theme) {
    const body = document.body;
    body.classList.remove('theme-dark', 'theme-light');

    if (theme === 'light') {
        body.classList.add('theme-light');
    } else if (theme === 'dark') {
        body.classList.add('theme-dark');
    } else if (theme === 'auto') {
        const prefersDark = window.matchMedia('(prefers-color-scheme: dark)').matches;
        body.classList.add(prefersDark ? 'theme-dark' : 'theme-light');
    }
}

function restorePreferences() {
    // Restore saved preferences from localStorage to DOM elements
    const savedPrivacy = localStorage.getItem('settings_privacy');
    const savedNotifications = localStorage.getItem('settings_notifications');
    const savedTheme = localStorage.getItem('settings_theme');

    if (savedPrivacy !== null) {
        const el = document.getElementById('togglePrivacy');
        if (el) el.checked = savedPrivacy === 'true';
    }
    if (savedNotifications !== null) {
        const el = document.getElementById('toggleNotifications');
        if (el) el.checked = savedNotifications === 'true';
    }
    if (savedTheme) {
        const el = document.getElementById('selectTheme');
        if (el) {
            el.value = savedTheme;
            applyTheme(savedTheme);
        }
    } else {
        // Default to dark theme if no preference saved
        const el = document.getElementById('selectTheme');
        if (el) el.value = 'dark';
        applyTheme('dark');
    }
}

export function initSettings() {
    // Restore saved preferences immediately on init
    restorePreferences();

    // --- Event delegation: CLICK events on document ---
    document.addEventListener('click', (e) => {
        const target = e.target;
        const id = target.id;

        // 1. Profile change button
        if (id === 'btnProfile' || target.closest('#btnProfile')) {
            e.preventDefault();
            const name = prompt('Введите ваше полное имя:');
            if (name && name.trim()) {
                showToast('Профиль обновлён!');
            }
            return;
        }

        // 5. Support button — redirect to support chat
        if (id === 'btnSupport' || target.closest('#btnSupport')) {
            e.preventDefault();
            window.location.href = '/support-chat/';
            return;
        }

        // 6. Reset settings button
        if (id === 'btnResetSettings' || target.closest('#btnResetSettings')) {
            e.preventDefault();
            if (confirm('Вы уверены, что хотите сбросить все настройки к значениям по умолчанию?')) {
                // Clear localStorage
                localStorage.removeItem('settings_privacy');
                localStorage.removeItem('settings_notifications');
                localStorage.removeItem('settings_theme');

                // Reset DOM elements to defaults
                const privacy = document.getElementById('togglePrivacy');
                const notifications = document.getElementById('toggleNotifications');
                const theme = document.getElementById('selectTheme');

                if (privacy) privacy.checked = true;
                if (notifications) notifications.checked = true;
                if (theme) theme.value = 'dark';
                applyTheme('dark');

                showToast('Настройки сброшены к значениям по умолчанию');
            }
            return;
        }
    });

    // --- Event delegation: CHANGE events on document ---
    document.addEventListener('change', (e) => {
        const target = e.target;
        const id = target.id;

        // 2. Privacy toggle
        if (id === 'togglePrivacy') {
            const value = target.checked;
            localStorage.setItem('settings_privacy', String(value));
            showToast(value ? 'Конфиденциальность включена' : 'Конфиденциальность выключена');
            return;
        }

        // 3. Notifications toggle
        if (id === 'toggleNotifications') {
            const value = target.checked;
            localStorage.setItem('settings_notifications', String(value));
            showToast(value ? 'Уведомления включены' : 'Уведомления выключены');
            return;
        }

        // 4. Theme selection
        if (id === 'selectTheme') {
            const theme = target.value;
            localStorage.setItem('settings_theme', theme);
            applyTheme(theme);
            const labels = { dark: 'Тёмная тема', light: 'Светлая тема', auto: 'Системная тема' };
            showToast(`Тема: ${labels[theme] || theme}`);
            return;
        }

    });
}