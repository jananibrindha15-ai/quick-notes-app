
const noteText = document.getElementById("noteText");
const saveBtn = document.getElementById("saveBtn");
const notesList = document.getElementById("notesList");
const message = document.getElementById("message");

// Load all notes
async function loadNotes() {
    try {
        const response = await fetch("/notes");
        const notes = await response.json();

        notesList.innerHTML = "";

        notes.forEach(note => {
            const card = document.createElement("div");
            card.className = "note-card";

            const content = document.createElement("p");
            content.textContent = note.text;

            const date = document.createElement("p");
            date.className = "note-date";
            date.textContent = note.created_at;

            card.appendChild(content);
            card.appendChild(date);
            notesList.appendChild(card);
        });

    } catch (error) {
        message.textContent = "Unable to load notes.";
    }
}

// Save a note
saveBtn.addEventListener("click", async () => {
    const text = noteText.value;

    try {
        const response = await fetch("/notes", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({ text: text })
        });

        const result = await response.json();

        if (!response.ok) {
            message.textContent = result.error;
            return;
        }

        message.textContent = "Note saved successfully!";
        noteText.value = "";

        await loadNotes();

    } catch (error) {
        message.textContent = "Something went wrong.";
    }
});

// Load notes when page opens
loadNotes();
