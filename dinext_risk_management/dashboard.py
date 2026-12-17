"""Optional navigation cards for the widget catalog."""

from frappe import _


def provide():
	return {
		"presets": {
			"dinext_risk_management.project_risk": {
				"title": _("Project Risk"),
				"app": "dinext_risk_management",
				"definition": {
					"kind": "navigation",
					"target_type": "DocType",
					"target": "Project Risk",
					"title": _("Project Risk"),
					"description": _(
						"Tracks risk category, impact, probability, response strategy, ownership, and financial reserves."
					),
					"icon": "solid-warning",
				},
			},
		},
	}
