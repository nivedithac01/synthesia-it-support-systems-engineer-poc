"""
Synthesia — IT Support Systems Engineer POC
IT Support Operations Dashboard

Demonstrates hands-on ability with ticket lifecycle tracking, SLA monitoring,
and support operations metrics relevant to the IT Support Systems Engineer role.

Tech: Okta, Azure AD, Jamf, Intune, Google Workspace, Slack, Notion, Zoom
"""

from sample_data import get_tickets, get_sla_metrics, get_kpi_summary


def display_dashboard():
    """Display the IT support operations dashboard."""
    print("=" * 60)
    print(f"  Synthesia — Support Operations Dashboard")
    print("=" * 60)

    # KPI Summary
    kpis = get_kpi_summary()
    print("\n--- KPI Summary ---")
    for kpi, value in kpis.items():
        print(f"  {kpi}: {value}")

    # SLA Metrics
    sla = get_sla_metrics()
    print("\n--- SLA Compliance ---")
    for metric, value in sla.items():
        print(f"  {metric}: {value}")

    # Active Tickets
    tickets = get_tickets()
    print(f"\n--- Active Tickets ({len(tickets)}) ---")
    for t in tickets:
        print(f"  [{t['id']}] {t['priority']} | {t['category']} | {t['summary']} | Assigned: {t['assignee']}")

    print("\n" + "=" * 60)
    return {"kpis": kpis, "sla": sla, "tickets": tickets}


if __name__ == "__main__":
    display_dashboard()
