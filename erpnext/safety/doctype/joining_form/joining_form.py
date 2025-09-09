# Copyright (c) 2025, Frappe Technologies Pvt. Ltd. and contributors
# For license information, please see license.txt

# import frappe
from frappe.model.document import Document


class JoiningForm(Document):
	# begin: auto-generated types
	# This code is auto-generated. Do not modify anything in this block.

	from typing import TYPE_CHECKING

	if TYPE_CHECKING:
		from frappe.types import DF

		aadhar_card_number: DF.Data | None
		age: DF.Int
		company_mail_id: DF.Data | None
		contractor: DF.Data | None
		date_of_birth: DF.Date | None
		emergency_contact_number: DF.Data | None
		employees_section: DF.Data | None
		first_name: DF.Data | None
		gender: DF.Literal["Male", "Female"]
		induction_given_by: DF.Data | None
		is_the_person_attended_the_induction_training: DF.Check
		last_name: DF.Data | None
		mobile_number: DF.Data | None
		permanent_address: DF.SmallText | None
		permanent_address_district: DF.Data | None
		permanent_address_pin: DF.Data | None
		permanent_address_state: DF.Data | None
		photo: DF.AttachImage | None
		position_title: DF.Data | None
		present_address: DF.SmallText | None
		present_address_district: DF.Data | None
		present_address_pin: DF.Data | None
		present_address_state: DF.Data | None
		safety_equipment_given_by_company: DF.Data | None
		universal_id_no: DF.Data | None
		work_start_date: DF.Date | None
	# end: auto-generated types

	pass
