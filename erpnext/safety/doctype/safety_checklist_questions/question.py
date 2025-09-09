# Copyright (c) 2025, Frappe Technologies Pvt. Ltd. and contributors
# For license information, please see license.txt

# import frappe
from frappe.model.document import Document


class Question(Document):
	# begin: auto-generated types
	# This code is auto-generated. Do not modify anything in this block.

	from typing import TYPE_CHECKING

	if TYPE_CHECKING:
		from frappe.types import DF

		check_point: DF.Text | None
		checked_by_electrician: DF.Check
		checked_by_p_and_m_incharge: DF.Check
		contractor_name: DF.Data | None
		date: DF.Date | None
		date_and_time: DF.Datetime | None
		document_no: DF.Data | None
		image: DF.AttachImage | None
		is_mandatory: DF.Literal["Yes", "No", "NA"]
		name1: DF.Data | None
		name_of_project: DF.Data | None
		parent: DF.Data
		parentfield: DF.Data
		parenttype: DF.Data
		remark: DF.SmallText | None
		revision_no: DF.Data | None
	# end: auto-generated types

	pass
