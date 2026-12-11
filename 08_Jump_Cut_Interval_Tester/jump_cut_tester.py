import tkinter as tk

class JumpCutApp:
    def __init__(self, root):
        self.root = root
        self.root.title("08. Jump-Cut Interval Tester")
        self.root.geometry("780x480")
        self.root.configure(bg="#181920")

        self.total_frames = 8
        self.active_frames = [True] * self.total_frames
        self.playing = False

        tk.Label(root, text="Jump-Cut Interval Tester", font=("Segoe UI", 15, "bold"), fg="#FFF", bg="#181920").pack(pady=(10, 2))
        tk.Label(root, text="Toggle middle frames ON/OFF below to remove action intervals and test jump-cut pacing.", font=("Segoe UI", 10), fg="#A1A1AA", bg="#181920").pack(pady=(0, 10))

        self.stage = tk.Canvas(root, width=520, height=230, bg="#252834", highlightthickness=2, highlightbackground="#444")
        self.stage.pack(pady=5)

        self.strip_frame = tk.Frame(root, bg="#181920")
        self.strip_frame.pack(pady=12)

        self.frame_btns = []
        for i in range(self.total_frames):
            btn_text = f"F{i+1}\nKEEP"
            btn = tk.Button(self.strip_frame, text=btn_text, width=8, height=3, font=("Segoe UI", 9, "bold"),
                            bg="#06D6A0", fg="#111", command=lambda idx=i: self.toggle_frame(idx))
            btn.grid(row=0, column=i, padx=4)
            self.frame_btns.append(btn)

        ctrl = tk.Frame(root, bg="#181920")
        ctrl.pack(pady=8)

        tk.Button(ctrl, text="▶ Play Cut", font=("Segoe UI", 10, "bold"), bg="#3B82F6", fg="#FFF", width=14, command=self.play_cut).pack(side="left", padx=6)
        tk.Button(ctrl, text="✂ Preset Jump Cut", font=("Segoe UI", 10, "bold"), bg="#F59E0B", fg="#111", width=16, command=self.preset_jump_cut).pack(side="left", padx=6)
        tk.Button(ctrl, text="Restore All", font=("Segoe UI", 10), bg="#52525B", fg="#FFF", width=12, command=self.restore_all).pack(side="left", padx=6)

        self.draw_stick_figure(0)

    def toggle_frame(self, idx):
        # Keep at least 2 frames active
        if self.active_frames[idx] and sum(self.active_frames) <= 2:
            return
        self.active_frames[idx] = not self.active_frames[idx]
        self.update_strip_ui()
        self.draw_stick_figure(idx)

    def update_strip_ui(self):
        for i, active in enumerate(self.active_frames):
            if active:
                self.frame_btns[i].configure(text=f"F{i+1}\nKEEP", bg="#06D6A0", fg="#111")
            else:
                self.frame_btns[i].configure(text=f"F{i+1}\nCUT", bg="#EF476F", fg="#FFF")

    def preset_jump_cut(self):
        # Keep start, skip middle motion, jump to end
        self.active_frames = [True, True, False, False, False, False, True, True]
        self.update_strip_ui()

    def restore_all(self):
        self.active_frames = [True] * self.total_frames
        self.update_strip_ui()

    def draw_stick_figure(self, frame_idx):
        self.stage.delete("all")
        # Floor
        self.stage.create_line(30, 195, 490, 195, fill="#64748B", width=3)

        # Stick figure walks across screen and raises arm
        x = 80 + frame_idx * 50
        arm_angle = -25 + frame_idx * 9
        leg_spread = 16 if frame_idx % 2 == 0 else 6

        # Head & Body
        self.stage.create_oval(x - 14, 75, x + 14, 103, outline="#FFD166", width=3)
        self.stage.create_line(x, 103, x, 155, fill="#FFD166", width=3)
        # Arms
        self.stage.create_line(x, 118, x - 22, 138, fill="#FFD166", width=3)
        self.stage.create_line(x, 118, x + 26, 118 - arm_angle, fill="#06D6A0", width=3)
        # Legs
        self.stage.create_line(x, 155, x - leg_spread, 195, fill="#FFD166", width=3)
        self.stage.create_line(x, 155, x + leg_spread, 195, fill="#FFD166", width=3)

        status = "INCLUDED" if self.active_frames[frame_idx] else "REMOVED (SKIPPED IN PLAYBACK)"
        self.stage.create_text(260, 24, text=f"Frame {frame_idx + 1} of {self.total_frames} — {status}", fill="#E2E8F0", font=("Segoe UI", 11, "bold"))

    def play_cut(self):
        if self.playing:
            return
        sequence = [i for i, keep in enumerate(self.active_frames) if keep]
        self.playing = True
        self._play_step(sequence, 0)

    def _play_step(self, seq, pos):
        if pos < len(seq):
            self.draw_stick_figure(seq[pos])
            self.root.after(260, lambda: self._play_step(seq, pos + 1))
        else:
            self.playing = False

if __name__ == "__main__":
    root = tk.Tk()
    app = JumpCutApp(root)
    root.mainloop()