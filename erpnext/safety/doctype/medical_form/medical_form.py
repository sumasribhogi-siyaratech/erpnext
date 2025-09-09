# Copyright (c) 2025, Frappe Technologies Pvt. Ltd. and contributors
# For license information, please see license.txt

# import frappe
from frappe.model.document import Document


class MedicalForm(Document):
	# begin: auto-generated types
	# This code is auto-generated. Do not modify anything in this block.

	from typing import TYPE_CHECKING

	if TYPE_CHECKING:
		from frappe.types import DF

		aadhaar_number: DF.Data | None
		age: DF.Int
		certificate_number: DF.Data | None
		date: DF.Date | None
		date_of_birth: DF.Date | None
		disability_details: DF.SmallText | None
		employment: DF.Data | None
		father_name: DF.Data | None
		fitness_status: DF.Literal["Fit", "Unfit"]
		functional_or_productive_abilities: DF.SmallText | None
		identification_marks: DF.Data | None
		job_profile: DF.Data | None
		medical_advice: DF.SmallText | None
		medical_inspector_signature: DF.Attach | None
		name1: DF.Data | None
		photo: DF.AttachImage | None
		reason_for_refusal_or_revocation: DF.SmallText | None
		relationship_son_or_daughter_or_wife_of: DF.Data | None
		residence: DF.SmallText | None
		seal: DF.Attach | None
		sex: DF.Literal["Male", "Female"]
		worker_signature: DF.AttachImage | None
		working_since: DF.Date | None
	# end: auto-generated types

	pass
