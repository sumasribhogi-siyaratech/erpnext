# Copyright (c) 2025, Frappe Technologies Pvt. Ltd. and contributors
# For license information, please see license.txt

# import frappe
from frappe.model.document import Document


class SafetyObservationsReport(Document):
	# begin: auto-generated types
	# This code is auto-generated. Do not modify anything in this block.

	from typing import TYPE_CHECKING

	if TYPE_CHECKING:
		from frappe.types import DF

		brief_description_of_non_conformance: DF.SmallText | None
		category: DF.Literal[None]
		completed_date: DF.Date | None
		compliance_image: DF.Attach | None
		corrective_action: DF.SmallText | None
		current_status: DF.Literal["Open", "Close"]
		date: DF.Date | None
		direct_cause: DF.SmallText | None
		hazard: DF.SmallText | None
		indirect_cause: DF.SmallText | None
		location: DF.Data | None
		name_of_observer: DF.Data | None
		name_of_safety_person: DF.Data | None
		observation_image: DF.Attach | None
		parent: DF.Data
		parentfield: DF.Data
		parenttype: DF.Data
		preventive_action: DF.SmallText | None
		project_name: DF.Data | None
		remark: DF.SmallText | None
		responsible_person_name: DF.Data | None
		responsible_vtp_person_name: DF.Data | None
		risk_level: DF.Literal["Low", "Medium", "High", "Critical"]
		target_date: DF.Date | None
	# end: auto-generated types

	pass
