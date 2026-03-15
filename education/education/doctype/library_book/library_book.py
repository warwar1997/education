# Copyright (c) 2026, Frappe Technologies and contributors
# For license information, please see license.txt

import frappe
from frappe import _
from frappe.model.document import Document

class LibraryBook(Document):
	def validate(self):
		if self.total_quantity < 0:
			frappe.throw(_("Total Quantity cannot be negative"))
		
		if self.is_new():
			self.available_quantity = self.total_quantity
		else:
			# If total quantity is updated, adjust available quantity
			old_total = frappe.db.get_value("Library Book", self.name, "total_quantity")
			if self.total_quantity != old_total:
				diff = self.total_quantity - old_total
				self.available_quantity += diff
				
				if self.available_quantity < 0:
					frappe.throw(_("Cannot reduce Total Quantity below currently issued books count"))
