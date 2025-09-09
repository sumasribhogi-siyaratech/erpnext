# Copyright (c) 2025, Frappe Technologies Pvt. Ltd. and contributors
# For license information, please see license.txt

# import frappe
from frappe.model.document import Document


class IncidentRecords(Document):
	# begin: auto-generated types
	# This code is auto-generated. Do not modify anything in this block.

	from typing import TYPE_CHECKING

	if TYPE_CHECKING:
		from frappe.types import DF

		accident_description: DF.SmallText | None
		age: DF.Int
		area: DF.Data | None
		body_part_injured: DF.Data | None
		contact_number_of_safety_member: DF.Data | None
		corrective_action_taken: DF.Data | None
		date_and_time_of_incident: DF.Datetime | None
		date_of_report: DF.Date | None
		date_of_resuming_duty: DF.Date | None
		designation: DF.Data | None
		designation_of_reporter: DF.Data | None
		evidence_photo: DF.Attach | None
		gender: DF.Literal["Male", "Female"]
		id_number: DF.Data | None
		incident_type: DF.Literal["Near Miss", "Accident"]
		investigation_findings: DF.Data | None
		investigation_team: DF.Data | None
		man_days_lost: DF.Int
		name_of_injured_person: DF.Data | None
		name_of_site: DF.Data | None
		name_of_the_safety_member: DF.Data | None
		nature_of_injury: DF.Literal["Minor", "Major", "Fatal", "Temporary Disability", "Permanent Disability", "Illness", "Near Miss"]
		nature_of_work: DF.Data | None
		preventive_action_suggested: DF.Data | None
		project_name: DF.Data | None
		report_prepared_by: DF.Data | None
		root_cause_of_incident: DF.Data | None
		type_of_injury: DF.Data | None
		witness: DF.Data | None
	# end: auto-generated types

	pass
