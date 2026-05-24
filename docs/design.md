# Design

## Architecture

Frontend-only React + TypeScript application.

Persistence uses browser LocalStorage.

No backend.

---

## State

App.tsx owns todo state.

State is passed down via props.

---

## File Structure

src/
├── components/
│   ├── TodoInput.tsx
│   ├── TodoItem.tsx
│   └── TodoList.tsx
├── types/
│   └── todo.ts
├── App.tsx
└── main.tsx

---

## Responsibilities

TodoInput
- Add todo

TodoItem
- Display todo
- Toggle completion
- Delete todo

TodoList
- Render list of todos

App
- State management
- Filtering
- LocalStorage sync
