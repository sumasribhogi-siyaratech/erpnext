# Copyright (c) 2025, Frappe Technologies Pvt. Ltd. and contributors
# For license information, please see license.txt

# import frappe
from frappe.model.document import Document


class SafetyInspection(Document):
	# begin: auto-generated types
	# This code is auto-generated. Do not modify anything in this block.

	from typing import TYPE_CHECKING

	if TYPE_CHECKING:
		from erpnext.safety.doctype.safety_checklist_questions.safety_checklist_questions import SafetyChecklistQuestions
		from frappe.types import DF

		date: DF.Date | None
		document_number: DF.Data | None
		inspection_form: DF.Table[SafetyChecklistQuestions]
		month: DF.Literal["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
		name_of_site: DF.Data | None
		revision_number: DF.Data | None
		safety_member_contact: DF.Data | None
		safety_member_name: DF.Data | None
		template_name: DF.Link | None
	# end: auto-generated types

	pass
