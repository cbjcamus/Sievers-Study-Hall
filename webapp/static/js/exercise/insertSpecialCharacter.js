function insertChar(char) {
    const input =
        document.getElementById("input-answer") ||
        document.getElementById("writing-answer");
    if (!input) return;

    const start = input.selectionStart ?? input.value.length;
    const end = input.selectionEnd ?? start;
    const text = input.value;

    input.value = text.slice(0, start) + char + text.slice(end);
    input.focus();

    const caret = start + char.length;
    input.setSelectionRange(caret, caret);
}
