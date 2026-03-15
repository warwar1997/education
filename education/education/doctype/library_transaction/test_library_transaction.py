# Copyright (c) 2026, Frappe Technologies and contributors
# For license information, please see license.txt

import frappe
import unittest
from frappe.utils import add_days, today

class TestLibraryTransaction(unittest.TestCase):
	def setUp(self):
		# Create a student
		if not frappe.db.exists("Student", "STUD-0001"):
			self.student = frappe.get_doc({
				"doctype": "Student",
				"first_name": "Test",
				"last_name": "Student",
				"student_email_id": "test_student@example.com"
			}).insert()
		else:
			self.student = frappe.get_doc("Student", "STUD-0001")

		# Create a library book
		if not frappe.db.exists("Library Book", "Test Book"):
			self.book = frappe.get_doc({
				"doctype": "Library Book",
				"book_name": "Test Book",
				"total_quantity": 5,
				"available_quantity": 5
			}).insert()
		else:
			self.book = frappe.get_doc("Library Book", "Test Book")

		# Create a library membership
		if not frappe.db.exists("Library Membership", {"student": self.student.name, "membership_status": "Active"}):
			self.membership = frappe.get_doc({
				"doctype": "Library Membership",
				"student": self.student.name,
				"membership_status": "Active",
				"join_date": today(),
				"expiry_date": add_days(today(), 30)
			}).insert().submit()
		else:
			self.membership = frappe.get_doc("Library Membership", {"student": self.student.name, "membership_status": "Active"})

	def test_issue_and_return(self):
		# Test book issue
		txn = frappe.get_doc({
			"doctype": "Library Transaction",
			"book": self.book.name,
			"student": self.student.name,
			"transaction_type": "Issue",
			"transaction_date": today(),
			"status": "Open"
		}).insert().submit()

		# Check book availability
		self.book.reload()
		self.assertEqual(self.book.available_quantity, 4)

		# Test book return
		return_txn = frappe.get_doc({
			"doctype": "Library Transaction",
			"book": self.book.name,
			"student": self.student.name,
			"transaction_type": "Return",
			"transaction_date": today()
		}).insert().submit()

		# Check book availability
		self.book.reload()
		self.assertEqual(self.book.available_quantity, 5)

		# Check issue status
		txn.reload()
		self.assertEqual(txn.status, "Closed")

	def test_issue_without_membership(self):
		# Create student without membership
		student_no_mem = frappe.get_doc({
			"doctype": "Student",
			"first_name": "No",
			"last_name": "Membership",
			"student_email_id": "no_mem@example.com"
		}).insert()

		txn = frappe.get_doc({
			"doctype": "Library Transaction",
			"book": self.book.name,
			"student": student_no_mem.name,
			"transaction_type": "Issue",
			"transaction_date": today()
		})
		self.assertRaises(frappe.ValidationError, txn.insert)

	def test_duplicate_issue(self):
		# Issue once
		frappe.get_doc({
			"doctype": "Library Transaction",
			"book": self.book.name,
			"student": self.student.name,
			"transaction_type": "Issue",
			"transaction_date": today(),
			"status": "Open"
		}).insert().submit()

		# Issue again
		txn2 = frappe.get_doc({
			"doctype": "Library Transaction",
			"book": self.book.name,
			"student": self.student.name,
			"transaction_type": "Issue",
			"transaction_date": today()
		})
		self.assertRaises(frappe.ValidationError, txn2.insert)
