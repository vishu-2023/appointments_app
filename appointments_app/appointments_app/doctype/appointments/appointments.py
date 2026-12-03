
# Copyright (c) 2026, vishu and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document


class Appointments(Document):

    def after_insert(self):
        queue_number = self.add_to_appointment_queue()
        print("Your queue number is:", queue_number)

    def add_to_appointment_queue(self):

        # Find existing Appointment Queue
        queue = frappe.get_list(
            "Appointment Queue",
            filters={
                "date": self.date,
                "shift": self.shift,
                "clinic": self.clinic
            },
            fields=["name"],
            limit=1
        )

        if queue:
            # Get existing queue document
            q = frappe.get_doc("Appointment Queue", queue[0].name)

        else:
            # Create new Appointment Queue
            q = frappe.get_doc({
                "doctype": "Appointment Queue",
                "date": self.date,
                "shift": self.shift,
                "clinic": self.clinic
            })

        # Add appointment to queue
        q.append("queue", {
            "appointment": self.name,
            "status": "Pending"
        })

        # Save queue
        q.save(ignore_permissions=True)

        # Return queue number
        return len(q.queue)
