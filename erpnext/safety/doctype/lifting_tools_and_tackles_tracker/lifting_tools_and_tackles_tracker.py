# Copyright (c) 2025, Frappe Technologies Pvt. Ltd. and contributors
# For license information, please see license.txt

# import frappe
from frappe.model.document import Document


class LiftingToolsandTacklesTracker(Document):
	# begin: auto-generated types
	# This code is auto-generated. Do not modify anything in this block.

	from typing import TYPE_CHECKING

	if TYPE_CHECKING:
		from frappe.types import DF

		brief_of_maintenance: DF.SmallText | None
		date_of_in_house_inspection: DF.Date | None
		identification_no: DF.Data | None
		next_due_date_of_in_house_inspection: DF.Data | None
		project_name: DF.Data | None
	# end: auto-generated types

	pass
