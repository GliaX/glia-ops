"""Sign-in page that defaults to the LDAP directory.

Frappe already knows how to authenticate against LDAP (LDAP Settings), but its
login page offers it as one button among several. Staff and volunteers asked
for a page whose default action is the directory login.
"""

import frappe
from frappe import _


def get_context(context):
	if frappe.session.user and frappe.session.user != "Guest":
		frappe.local.flags.redirect_location = "/app"
		raise frappe.Redirect

	context.no_cache = 1
	context.title = "Sign in"
	try:
		ldap = frappe.get_doc("LDAP Settings")
		context.ldap_enabled = bool(ldap.enabled)
		context.ldap_url = ldap.ldap_server_url or ""
	except Exception:
		context.ldap_enabled = False
		context.ldap_url = ""
