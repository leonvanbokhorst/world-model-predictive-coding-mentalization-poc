# world_model_poc/environment.py


class Room:
    def __init__(self):
        self.objects = {
            "key": "on the table",
            "box": "locked",
            "book": "on the table",
            "chair": "near the table",
            "table": "in the center of the room",
            "table_inspected": False,  # The secret to a dynamic world!
        }
        print(
            "Environment: A room with a table, a chair, and a locked box. Other items may not be immediately visible."
        )

    def get_state_description(self):
        descriptions = []
        # Describe what's always visible
        descriptions.append(f"The box is {self.objects['box']}.")
        descriptions.append(f"The chair is {self.objects['chair']}.")
        descriptions.append(f"The table is {self.objects['table']}.")

        # Describe items on the table vs. in possession
        items_on_table = []
        if self.objects["table_inspected"]:
            if self.objects["key"] == "on the table":
                items_on_table.append("a key")
            if self.objects["book"] == "on the table":
                items_on_table.append("a book")

        if items_on_table:
            descriptions.append(f"On the table, there is {', '.join(items_on_table)}.")

        # Describe agent's inventory
        items_in_possession = []
        if self.objects["key"] == "in TargetAgent's possession":
            items_in_possession.append("a key")
        if self.objects["book"] == "in TargetAgent's possession":
            items_in_possession.append("a book")

        if items_in_possession:
            descriptions.append(
                f"The TargetAgent is holding {', '.join(items_in_possession)}."
            )

        return " ".join(descriptions)

    def update_state(self, action):
        if action == "inspect table":
            if not self.objects["table_inspected"]:
                self.objects["table_inspected"] = True
                return "TargetAgent inspects the table and discovers a key and a book."
            else:
                return "TargetAgent inspects the table again, but finds nothing new."
        elif action == "pick up key":
            if (
                self.objects["table_inspected"]
                and self.objects["key"] == "on the table"
            ):
                self.objects["key"] = "in TargetAgent's possession"
                return "TargetAgent picked up the key from the table."
            else:
                return "TargetAgent can't see a key to pick up."
        elif action == "pick up book":
            if (
                self.objects["table_inspected"]
                and self.objects["book"] == "on the table"
            ):
                self.objects["book"] = "in TargetAgent's possession"
                return "TargetAgent picked up the book from the table."
            else:
                return "TargetAgent can't see a book to pick up."
        elif action == "unlock box":
            if self.objects["key"] == "in TargetAgent's possession":
                if self.objects["box"] == "locked":
                    self.objects["box"] = "unlocked"
                    return "TargetAgent used the key to unlock the box."
                else:
                    return "The box is already unlocked."
            else:
                return "TargetAgent does not have the key."
        elif action == "sit on chair":
            if self.objects["book"] == "in TargetAgent's possession":
                return "TargetAgent sat on the chair to read the book."
            else:
                return "TargetAgent sat on the chair."
        return f"TargetAgent performs an unknown or unhelpful action: {action}"
