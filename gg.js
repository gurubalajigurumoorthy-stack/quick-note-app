async function loadNotes() {

    const res = await fetch("/notes");
    const notes = await res.json();

    let html = "";

    notes.forEach(note => {
        html += `<div class="card">${note.content}</div>`;
    });

    document.getElementById("notes").innerHTML = html;
}

async function saveNote() {

    const note = document.getElementById("note").value;

    await fetch("/notes", {
        method: "POST",
        headers: {
            "Content-Type":"application/json"
        },
        body: JSON.stringify({
            content: note
        })
    });

    document.getElementById("note").value = "";

    loadNotes();
}

loadNotes();