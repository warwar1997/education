# Copyright (c) 2026, Frappe Technologies and contributors
# For license information, please see license.txt

import frappe
from frappe import _
from frappe.model.document import Document
from frappe.utils import getdate, today

class LibraryMembership(Document):
	def validate(self):
		self.validate_existing_membership()
		self.validate_dates()

	def validate_existing_membership(self):
		if self.membership_status == "Active":
			existing_membership = frappe.db.exists("Library Membership", {
				"student": self.student,
				"membership_status": "Active",
				"name": ["!=", self.name],
				"docstatus": 1
			})
			if existing_membership:
				frappe.throw(_("Student {0} already has an active Library Membership: {1}").format(self.student, existing_membership))

	def validate_dates(self):
		if self.join_date and self.expiry_date and getdate(self.join_date) > getdate(self.expiry_date):
			frappe.throw(_("Expiry Date cannot be before Join Date"))
		
		if self.expiry_date and getdate(self.expiry_date) < getdate(today()):
			self.membership_status = "Inactive"
