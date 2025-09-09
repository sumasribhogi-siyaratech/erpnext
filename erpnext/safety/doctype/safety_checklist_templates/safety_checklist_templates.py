# Copyright (c) 2025, Frappe Technologies Pvt. Ltd. and contributors
# For license information, please see license.txt

# import frappe
from frappe.model.document import Document


class SafetyChecklistTemplates(Document):
	# begin: auto-generated types
	# This code is auto-generated. Do not modify anything in this block.

	from typing import TYPE_CHECKING

	if TYPE_CHECKING:
		from erpnext.safety.doctype.safety_checklist_questions.safety_checklist_questions import SafetyChecklistQuestions
		from frappe.types import DF

		approved_by: DF.Data | None
		checked_by: DF.Literal["Electrician", "P & M Incharge", "Operator", "Supervisor", "V & M Incharge", "Contractor Safety Officer", "Engineer", "Work Incharge", "EHS Representative", "Site Incharge", "M/C Operator"]
		clientconsultant_representative: DF.Data | None
		contract_name: DF.Data | None
		date: DF.Date | None
		date_and_time: DF.Datetime | None
		document_number: DF.Data | None
		location: DF.Data | None
		name1: DF.Data | None
		name_of_the_project: DF.Data | None
		prepared_by: DF.Data | None
		reviewed_by: DF.Data | None
		revision_number: DF.Data | None
		safety_template_form: DF.Table[SafetyChecklistQuestions]
		safety_template_name: DF.Data | None
		signature: DF.Data | None
		verified_by: DF.Literal["P & M Incharge", "EHS Officer", "Safety Officer", "Client Safety Officer"]
	# end: auto-generated types

	pass
