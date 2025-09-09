# Copyright (c) 2025, Frappe Technologies Pvt. Ltd. and contributors
# For license information, please see license.txt

# import frappe
from frappe.model.document import Document


class Fullbodysafetyharness(Document):
	# begin: auto-generated types
	# This code is auto-generated. Do not modify anything in this block.

	from typing import TYPE_CHECKING

	if TYPE_CHECKING:
		from frappe.types import DF

		all_stitching: DF.Literal["Good", "Worn", "Replace"]
		body_pad: DF.Literal["Good", "Worn", "Replace"]
		d_rings_and_buckles: DF.Literal["Good", "Worn", "Replace"]
		date_of_equipment_placed_in_service: DF.Date | None
		harness_webbing_and_leather: DF.Literal["Good", "Worn", "Replace"]
		identification_number: DF.Data | None
		lanyard_condition: DF.Literal["Good", "Worn", "Replace"]
		manufacturer: DF.Data | None
		remark: DF.SmallText | None
		rivets_and_eyelets: DF.Literal["Good", "Worn", "Replace"]
		snap_hook_safety_latch: DF.Literal["Good", "Worn", "Replace"]
	# end: auto-generated types

	pass
