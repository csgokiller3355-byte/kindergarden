import { initNavigation } from './dashboard-f/navigation.js';
import { initSettings } from './dashboard-f/settings.js';
import { initHomework } from './dashboard-f/homework.js'; // Подключаем логику ДЗ

function showToast(message) {
    const toast = document.getElementById('toast');
    const toastMessage = document.getElementById('toastMessage');

    // Если элементов тоста нет на странице, просто выходим и не ломаем код
    if (!toast || !toastMessage) return;

    toastMessage.textContent = message;
    toast.classList.remove('hidden');

    // Автоматическое скрытие через 3 секунды
    setTimeout(() => {
        toast.classList.add('hidden');
    }, 3000);
}
window.showToast = showToast;

document.addEventListener('DOMContentLoaded', () => {
    // Запускаем все модули интерфейса
    initNavigation();
    initHomework();     // <--- Вот здесь заработают вкладки ДЗ!
    initSettings();
});