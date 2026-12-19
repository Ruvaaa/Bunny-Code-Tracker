# Bunny Code Tracker

A small pixel bunny that keeps you company while you code.

**Bunny Code Tracker** is a VS Code extension that places a pixel bunny next to your code and follows your cursor as you move through the file.

Whether you're debugging, studying, or spending way too long in your editor, your bunny is there.

---

## Preview

### Bunny in the IDE

![Bunny Code Tracker in VS Code](bunny.png)

The bunny stays alongside your code and follows the line where your cursor is currently positioned.

### Activating Bunny Code Tracker

Once Installed, you'll see a button on the status bar below your IDE that says "🐰 Bunny: Off". Click this button to switch it on, and click it to switch it off.

![Activating Bunny Code Tracker](activate.png)

---

## Features

* Pixel-art bunny companion in white, black, or brown, plus a hedgehog
* Follows your cursor as you move through your code
* Designed specifically for VS Code
* Lightweight and simple
* Works directly inside the editor
* Custom pixel-art animation frames

---

## Getting Started

### 1. Open the Command Palette

Press:

```text
Ctrl + Shift + P
```

### 2. Start Bunny Code Tracker

Search for:

```text
Bunny Code Tracker: Start
```

Press **Enter**.

Your bunny will appear next to your current cursor position.

### 3. Move through your code

Move your cursor to another line and the bunny follows.

For example:

```text
Line 63 → Line 2
```

The bunny moves with you.

### Cursor distance

By default, the bunny stops 64 pixels away from the cursor so it doesn't cover
the insertion point. Adjust **Bunny Code Tracker: Cursor Distance** in VS Code
Settings (0-300 pixels) to change the gap.

### Choose your companion

Open the Command Palette with **Ctrl+Shift+P** (or **Cmd+Shift+P** on macOS),
run **Bunny Code Tracker: Choose Companion**, then select the white, black, or
brown bunny, or the hedgehog. Your choice is saved in VS Code settings.

You can also select **Bunny Code Tracker: Companion** in Settings. The
standalone preview accepts
`--companion=black`, `--companion=brown`, or `--companion=hedgehog` when running
`npm run bunny:test`.

---

## Bunny States

The project includes several pixel-art animation frames:

| State | Frames |
| ----- | -----: |
| Idle  |      4 |
| Hop   |      6 |
| Run   |      8 |
| Sleep |      2 |

The goal is for the bunny to feel like a small character living inside your coding environment rather than simply being an icon attached to the editor.

---

## Built With

* TypeScript
* VS Code Extension API
* Node.js
* Custom pixel-art assets

---

## Project Structure

```text
bunny-code-tracker/
│
├── assets/
│   ├── bunny/
│   │   ├── idle-1.png
│   │   ├── idle-2.png
│   │   ├── idle-3.png
│   │   ├── idle-4.png
│   │   ├── hop-1.png
│   │   ├── ...
│   │   ├── run-1.png
│   │   ├── ...
│   │   └── sleep-2.png
│   │
│   └── screenshots/
│       ├── bunny-in-ide.png
│       └── activate-bunny.png
│
├── src/
│   └── extension.ts
│
├── package.json
└── README.md
```

---

## Development

Clone the repository and install the dependencies:

```bash
npm install
```

Compile the extension:

```bash
npm run compile
```

Then open the project in VS Code and press:

```text
F5
```

This launches a new **Extension Development Host** where Bunny Code Tracker can be tested.

---

## What's Next?

Bunny Code Tracker is still being developed.

Planned improvements include:

* Run animation when moving across the editor
* Hop animation for shorter movements
* Ear movement
* Blinking
* Sleeping when inactive
* More bunny states and animations
* Customization options
* Additional companion options

---

## Why I Made This

I wanted coding to feel a little less like staring at a wall of text.

So I made a bunny.

That's basically it.

A small coding companion that follows me around my editor and makes the workspace feel a little more alive.

---

## License

This project is open source. See the repository license for details.
