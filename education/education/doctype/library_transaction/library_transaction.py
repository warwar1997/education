# Copyright (c) 2026, Frappe Technologies and contributors
# For license information, please see license.txt

import frappe
from frappe import _
from frappe.model.document import Document
from frappe.utils import getdate

class LibraryTransaction(Document):
	def validate(self):
		self.validate_membership()
		if self.transaction_type == "Issue":
			self.validate_book_availability()
			self.validate_already_issued()
			self.validate_max_books_limit()
		elif self.transaction_type == "Return":
			self.validate_return()

	def on_submit(self):
		self.update_book_status()
		if self.transaction_type == "Return":
			self.close_issue_transaction()

	def validate_membership(self):
		membership = frappe.db.get_value("Library Membership", 
			{"student": self.student, "membership_status": "Active", "docstatus": 1}, 
			["name", "expiry_date"], as_dict=True)
		
		if not membership:
			frappe.throw(_("Student {0} does not have an active Library Membership").format(self.student))
		
		if membership.expiry_date and getdate(membership.expiry_date) < getdate(self.transaction_date):
			frappe.throw(_("Library Membership for student {0} has expired").format(self.student))

	def validate_book_availability(self):
		available_quantity = frappe.db.get_value("Library Book", self.book, "available_quantity")
		if available_quantity <= 0:
			frappe.throw(_("Book {0} is not available for issue").format(self.book))

	def validate_already_issued(self):
		existing_issue = frappe.db.exists("Library Transaction", {
			"student": self.student,
			"book": self.book,
			"transaction_type": "Issue",
			"status": "Open",
			"docstatus": 1
		})
		if existing_issue:
			frappe.throw(_("Book {0} is already issued to student {1}").format(self.book, self.student))

	def validate_max_books_limit(self):
		# Standard limit of 5 books per student, could be moved to Education Settings
		max_limit = frappe.db.get_single_value("Education Settings", "max_books_limit") or 5
		current_issued = frappe.db.count("Library Transaction", {
			"student": self.student,
			"transaction_type": "Issue",
			"status": "Open",
			"docstatus": 1
		})
		if current_issued >= max_limit:
			frappe.throw(_("Student {0} has already reached the maximum borrowing limit of {1} books").format(self.student, max_limit))

	def validate_return(self):
		issue_transaction = frappe.db.exists("Library Transaction", {
			"student": self.student,
			"book": self.book,
			"transaction_type": "Issue",
			"status": "Open",
			"docstatus": 1
		})
		if not issue_transaction:
			frappe.throw(_("No open issue record found for book {0} and student {1}").format(self.book, self.student))

	def update_book_status(self):
		book = frappe.get_doc("Library Book", self.book)
		if self.transaction_type == "Issue":
			book.available_quantity -= 1
		else:
			book.available_quantity += 1
		book.save()

	def close_issue_transaction(self):
		issue_txn_name = frappe.db.get_value("Library Transaction", {
			"student": self.student,
			"book": self.book,
			"transaction_type": "Issue",
			"status": "Open",
			"docstatus": 1
		}, "name")
		if issue_txn_name:
			frappe.db.set_value("Library Transaction", issue_txn_name, "status", "Closed")
			self.status = "Closed"
