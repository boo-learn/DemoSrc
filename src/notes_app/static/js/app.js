// Notes App - JavaScript функции

/**
 * Подтвердить удаление заметки
 */
function confirmDelete(noteId) {
    return confirm('Вы уверены, что хотите удалить эту заметку?');
}

/**
 * Отправить заметку через API
 */
async function createNoteAPI(title, content) {
    try {
        const response = await fetch('/notes/api/notes', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                title: title,
                content: content
            })
        });

        if (!response.ok) {
            throw new Error('Ошибка при создании заметки');
        }

        const note = await response.json();
        console.log('Заметка создана:', note);
        return note;
    } catch (error) {
        console.error('Ошибка:', error);
        alert('Не удалось создать заметку');
    }
}

/**
 * Получить все заметки через API
 */
async function fetchNotesAPI() {
    try {
        const response = await fetch('/notes/api/notes');

        if (!response.ok) {
            throw new Error('Ошибка при получении заметок');
        }

        const notes = await response.json();
        return notes;
    } catch (error) {
        console.error('Ошибка:', error);
        alert('Не удалось получить заметки');
        return [];
    }
}

/**
 * Обновить заметку через API
 */
async function updateNoteAPI(noteId, title, content) {
    try {
        const response = await fetch(`/notes/api/notes/${noteId}`, {
            method: 'PUT',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                title: title,
                content: content
            })
        });

        if (!response.ok) {
            throw new Error('Ошибка при обновлении заметки');
        }

        const note = await response.json();
        console.log('Заметка обновлена:', note);
        return note;
    } catch (error) {
        console.error('Ошибка:', error);
        alert('Не удалось обновить заметку');
    }
}

/**
 * Удалить заметку через API
 */
async function deleteNoteAPI(noteId) {
    try {
        const response = await fetch(`/notes/api/notes/${noteId}`, {
            method: 'DELETE'
        });

        if (!response.ok) {
            throw new Error('Ошибка при удалении заметки');
        }

        console.log('Заметка удалена');
        return true;
    } catch (error) {
        console.error('Ошибка:', error);
        alert('Не удалось удалить заметку');
        return false;
    }
}

// Инициализация при загрузке страницы
document.addEventListener('DOMContentLoaded', function() {
    console.log('Notes App загружено');

    // Автосохранение содержимого формы в localStorage
    const titleInput = document.getElementById('title');
    const contentInput = document.getElementById('content');

    if (titleInput && contentInput) {
        // Восстановить из localStorage при загрузке
        const savedTitle = localStorage.getItem('draft-title');
        const savedContent = localStorage.getItem('draft-content');

        if (savedTitle) titleInput.value = savedTitle;
        if (savedContent) contentInput.value = savedContent;

        // Сохранять при каждом изменении
        titleInput.addEventListener('input', function() {
            localStorage.setItem('draft-title', this.value);
        });

        contentInput.addEventListener('input', function() {
            localStorage.setItem('draft-content', this.value);
        });
    }
});

