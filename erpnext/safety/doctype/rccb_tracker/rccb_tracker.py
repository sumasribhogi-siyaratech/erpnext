# Copyright (c) 2025, Frappe Technologies Pvt. Ltd. and contributors
# For license information, please see license.txt

# import frappe
from frappe.model.document import Document


class RCCBTracker(Document):
	# begin: auto-generated types
	# This code is auto-generated. Do not modify anything in this block.

	from typing import TYPE_CHECKING

	if TYPE_CHECKING:
		from frappe.types import DF

		location: DF.Data | None
		project_name: DF.Data | None
		rccb_number: DF.Data | None
		rccb_rated_current: DF.Int
		test_result: DF.Literal["Pass", "Fail"]
		tripping_time: DF.Data | None
	# end: auto-generated types

	pass
