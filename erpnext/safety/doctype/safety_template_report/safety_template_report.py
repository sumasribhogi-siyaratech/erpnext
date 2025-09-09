# Copyright (c) 2025, Frappe Technologies Pvt. Ltd. and contributors
# For license information, please see license.txt

# import frappe
from frappe.model.document import Document


class SafetyTemplateReport(Document):
	# begin: auto-generated types
	# This code is auto-generated. Do not modify anything in this block.

	from typing import TYPE_CHECKING

	if TYPE_CHECKING:
		from erpnext.safety.doctype.safety_checklist_questions.safety_checklist_questions import SafetyChecklistQuestions
		from erpnext.safety.doctype.safety_observations_report.safety_observations_report import SafetyObservationsReport
		from frappe.types import DF

		safety_observation_report: DF.Table[SafetyObservationsReport]
		safety_template_form: DF.Table[SafetyChecklistQuestions]
		template_name: DF.Link | None
	# end: auto-generated types

	pass
