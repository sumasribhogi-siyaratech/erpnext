# Copyright (c) 2025, Frappe Technologies Pvt. Ltd. and contributors
# For license information, please see license.txt

# import frappe
from frappe.model.document import Document


class FirstAidRegister(Document):
	# begin: auto-generated types
	# This code is auto-generated. Do not modify anything in this block.

	from typing import TYPE_CHECKING

	if TYPE_CHECKING:
		from frappe.types import DF

		accident_description: DF.SmallText | None
		age: DF.Int
		area: DF.Data | None
		body_part_injured: DF.Data | None
		date_and_time_of_incident: DF.Datetime | None
		designation: DF.Data | None
		gender: DF.Literal["Male", "Female"]
		id_number: DF.Data | None
		name_of_injured_person: DF.Data | None
		preventive_action_suggested: DF.Data | None
		project_name: DF.Data | None
		root_cause_of_incident: DF.Data | None
		status: DF.Literal["Open", "Pending", "Closed"]
		type_of_injury: DF.Data | None
	# end: auto-generated types

	pass
