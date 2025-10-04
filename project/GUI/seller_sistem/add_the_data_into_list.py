from customtkinter import CTkLabel, CTkButton, CTkEntry, CTkFrame
# from search_data import database

class AddData:
    def __init__(self):
        # self.db = database()
        # Track pending rows: each with its own id, entry, frame, and row index
        self.pending = []  # list of dicts: {frame2, row, id, entry, frame}

    def add_data_into_frame(self, frame2, ID, i):
        # Determine next available row index in frame2's grid
        if frame2.winfo_children():
            existing_rows = [child.grid_info().get("row", 0) for child in frame2.winfo_children()]
            next_row = max(existing_rows) + 1
        else:
            next_row = 0

        data = self.db.show_by_id(show_id=ID)

        # Create a row container frame
        row_frame = CTkFrame(frame2, corner_radius=10)
        row_frame.grid(row=next_row, column=0, columnspan=3, sticky="ew", pady=5)
        row_frame.grid_columnconfigure((0, 1, 2, 3, 4), weight=1)

        # Render labels for selected record
        CTkLabel(row_frame, text=data[1], font=("Arial", 10)).grid(row=0, column=0)
        CTkLabel(row_frame, text=data[2], font=("Arial", 10)).grid(row=0, column=1)
        CTkLabel(row_frame, text=data[3], font=("Arial", 10)).grid(row=0, column=2)

        # Entry for yok value
        entry = CTkEntry(row_frame, width=50, height=20)
        entry.grid(row=0, column=3)

        # Delete button for this row only
        CTkButton(
            row_frame,
            text="delete",
            width=40,
            command=lambda: self.delete_row(frame2, next_row),
        ).grid(row=0, column=4)

        # Store this row in pending list to be saved later
        self.pending.append({
            "frame2": frame2,
            "row": next_row,
            "id": ID,
            "entry": entry,
            "frame": row_frame,
        })

    def delete_row(self, frame2, row):
        # Remove UI widgets for the specified row
        for widget in frame2.grid_slaves(row=row):
            widget.destroy()
        # Remove from pending list
        self.pending = [p for p in self.pending if not (p["frame2"] is frame2 and p["row"] == row)]

    def save_data(self):
        # Save all rows currently in pending; after saving, clear them from UI and list
        processed = []
        for item in list(self.pending):
            try:
                val_str = item["entry"].get().strip()
                if not val_str:
                    continue  # skip empty entries
                yok = float(val_str)
                self.db.nigative(test_id=item["id"], yok=yok)
                # Remove the row UI after successful save
                for widget in item["frame2"].grid_slaves(row=item["row"]):
                    widget.destroy()
                processed.append(item)
            except Exception as e:
                # Avoid crashing the app; print for debugging
                print(e)
        # Purge processed rows from the pending list
        for item in processed:
            try:
                self.pending.remove(item)
            except ValueError:
                pass