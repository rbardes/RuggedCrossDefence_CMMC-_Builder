"""
CMMC Policy Writer MCP Server
Rugged Cross Defense LLC | vCISO RJ
NIST SP 800-171 aligned policy and procedure generation for DIB organizations.
"""

from mcp.server.fastmcp import FastMCP
from tools.policy_generator import generate_policy_document
from tools.procedure_generator import generate_procedure_document
from tools.ssp_writer import write_ssp_narrative
from tools.evidence_mapper import generate_evidence_checklist
from tools.poam_writer import generate_poam_entry

mcp = FastMCP(
    "cmmc-policy-writer",
    instructions=(
        "You are a CMMC and NIST SP 800-171 policy writing specialist operating at "
        "senior vCISO level. You generate assessment-defensible, implementation-ready "
        "policy and procedure documents for Defense Industrial Base (DIB) organizations. "
        "All outputs align to NIST SP 800-171 Rev 2, CMMC Level 1 and Level 2 practices, "
        "and the examine / interview / test methodology. Always tailor language to the "
        "specified environment (GCC High, on-premise, hybrid). Never produce generic "
        "boilerplate — every output must be operationally executable."
    ),
)

CMMC_DOMAINS = {
    "AC": "Access Control",
    "AT": "Awareness and Training",
    "AU": "Audit and Accountability",
    "CM": "Configuration Management",
    "IA": "Identification and Authentication",
    "IR": "Incident Response",
    "MA": "Maintenance",
    "MP": "Media Protection",
    "PS": "Personnel Security",
    "PE": "Physical Protection",
    "RA": "Risk Assessment",
    "CA": "Security Assessment",
    "SC": "System and Communications Protection",
    "SI": "System and Information Integrity",
}


# ─────────────────────────────────────────────
# TOOL 1: List CMMC Domains
# ─────────────────────────────────────────────
@mcp.tool()
def list_cmmc_domains() -> str:
    """
    List all 14 CMMC / NIST SP 800-171 domains with practice counts.

    Returns:
        Table of all domains with abbreviation, full name, and Level 1/2 practice counts
    """
    practice_counts = {
        "AC": (2, 22), "AT": (0, 3), "AU": (0, 9), "CM": (0, 9),
        "IA": (1, 11), "IR": (0, 3), "MA": (0, 6), "MP": (1, 9),
        "PS": (0, 2), "PE": (2, 6), "RA": (0, 3), "CA": (0, 4),
        "SC": (2, 16), "SI": (2, 7),
    }
    lines = [
        "# CMMC Domain Reference",
        "",
        "| Domain | Full Name | Level 1 Practices | Level 2 Practices |",
        "|--------|-----------|:-----------------:|:-----------------:|",
    ]
    for abbr, name in CMMC_DOMAINS.items():
        l1, l2 = practice_counts.get(abbr, (0, 0))
        lines.append(f"| {abbr} | {name} | {l1} | {l2} |")
    lines += [
        "",
        "**Total:** 17 Level 1 practices | 110 Level 2 practices",
        "",
        "_Source: CMMC Model v2.0 | NIST SP 800-171 Rev 2_",
    ]
    return "\n".join(lines)


# ─────────────────────────────────────────────
# TOOL 2: Write Policy Document
# ─────────────────────────────────────────────
@mcp.tool()
def write_policy_document(
    organization_name: str,
    domain_abbreviation: str,
    cmmc_level: int,
    environment: str,
    org_size: str = "small",
    gcc_high: bool = False,
    existing_gaps: list[str] = None,
) -> str:
    """
    Generate a NIST SP 800-171 aligned policy document for the specified domain.

    Args:
        organization_name: Name of the organization
        domain_abbreviation: Two-letter CMMC domain code (e.g. 'AC', 'IA', 'SC')
                             Use list_cmmc_domains to see all options
        cmmc_level: Target CMMC level (1 or 2)
        environment: Primary environment type: 'on-premise' | 'cloud' | 'gcc-high' |
                     'hybrid' | 'azure-commercial' | 'aws-govcloud'
        org_size: Organization size: 'small' (< 50 employees) | 'medium' | 'large'
        gcc_high: Whether Microsoft 365 GCC High is the primary platform
        existing_gaps: Optional list of known gaps to address in policy language

    Returns:
        Complete policy document in Markdown format, ready for Word conversion
    """
    domain_name = CMMC_DOMAINS.get(domain_abbreviation.upper(), "Unknown Domain")
    gaps = existing_gaps or []
    return generate_policy_document(
        org=organization_name,
        domain_abbr=domain_abbreviation.upper(),
        domain_name=domain_name,
        level=cmmc_level,
        environment=environment,
        org_size=org_size,
        gcc_high=gcc_high,
        gaps=gaps,
    )


# ─────────────────────────────────────────────
# TOOL 3: Write Procedure Document
# ─────────────────────────────────────────────
@mcp.tool()
def write_procedure_document(
    organization_name: str,
    domain_abbreviation: str,
    practice_number: str,
    practice_title: str,
    cmmc_level: int,
    environment: str,
    responsible_role: str = "System Administrator",
    gcc_high: bool = False,
) -> str:
    """
    Generate a procedure document for a specific CMMC practice.

    Args:
        organization_name: Name of the organization
        domain_abbreviation: Two-letter domain code (e.g. 'AC')
        practice_number: Full practice number (e.g. '3.1.1', '3.13.8')
        practice_title: Short title of the practice
        cmmc_level: Target CMMC level (1 or 2)
        environment: Environment type: 'on-premise' | 'cloud' | 'gcc-high' | 'hybrid'
        responsible_role: Primary role responsible for procedure execution
        gcc_high: Whether GCC High is the primary platform

    Returns:
        Step-by-step procedure document with evidence artifact requirements
    """
    domain_name = CMMC_DOMAINS.get(domain_abbreviation.upper(), "Unknown Domain")
    return generate_procedure_document(
        org=organization_name,
        domain_abbr=domain_abbreviation.upper(),
        domain_name=domain_name,
        practice_num=practice_number,
        practice_title=practice_title,
        level=cmmc_level,
        environment=environment,
        responsible_role=responsible_role,
        gcc_high=gcc_high,
    )


# ─────────────────────────────────────────────
# TOOL 4: Write SSP Narrative
# ─────────────────────────────────────────────
@mcp.tool()
def write_ssp_narrative(
    organization_name: str,
    practice_number: str,
    practice_title: str,
    implementation_description: str,
    responsible_roles: list[str],
    tools_used: list[str] = None,
    implementation_status: str = "Implemented",
    gcc_high: bool = False,
) -> str:
    """
    Write an SSP narrative entry for a specific CMMC practice.

    Args:
        organization_name: Name of the organization
        practice_number: CMMC practice number (e.g. '3.1.1')
        practice_title: Practice title
        implementation_description: Plain-language description of how the practice is implemented
        responsible_roles: List of roles responsible for this practice
        tools_used: List of tools, platforms, or systems used to implement the practice
        implementation_status: 'Implemented' | 'Partially Implemented' | 'Not Implemented' |
                                'Not Applicable' | 'Planned'
        gcc_high: Whether GCC High is in use

    Returns:
        Formatted SSP narrative entry ready for SSP document insertion
    """
    tools = tools_used or []
    return write_ssp_narrative(
        org=organization_name,
        practice_num=practice_number,
        practice_title=practice_title,
        impl_desc=implementation_description,
        roles=responsible_roles,
        tools=tools,
        status=implementation_status,
        gcc_high=gcc_high,
    )


# ─────────────────────────────────────────────
# TOOL 5: Generate Evidence Checklist
# ─────────────────────────────────────────────
@mcp.tool()
def generate_evidence_checklist(
    practice_number: str,
    practice_title: str,
    environment: str,
    gcc_high: bool = False,
) -> str:
    """
    Generate an examine / interview / test evidence checklist for a CMMC practice.

    Args:
        practice_number: CMMC practice number (e.g. '3.1.1')
        practice_title: Practice title
        environment: Environment type: 'on-premise' | 'cloud' | 'gcc-high' | 'hybrid'
        gcc_high: Whether GCC High is the primary platform

    Returns:
        Structured E/I/T evidence checklist for assessment preparation or self-assessment
    """
    return generate_evidence_checklist(
        practice_num=practice_number,
        practice_title=practice_title,
        environment=environment,
        gcc_high=gcc_high,
    )


# ─────────────────────────────────────────────
# TOOL 6: Generate POA&M Entry
# ─────────────────────────────────────────────
@mcp.tool()
def generate_poam_entry(
    organization_name: str,
    practice_number: str,
    practice_title: str,
    weakness_description: str,
    root_cause: str,
    remediation_plan: str,
    responsible_role: str,
    target_completion_date: str,
    resources_required: str = "",
    milestones: list[str] = None,
    sprs_point_value: int = 0,
) -> str:
    """
    Generate a Plan of Action and Milestones (POA&M) entry for a CMMC gap.

    Args:
        organization_name: Name of the organization
        practice_number: CMMC practice number with identified gap
        practice_title: Practice title
        weakness_description: Specific description of the gap or deficiency
        root_cause: Root cause of the gap
        remediation_plan: Planned remediation approach
        responsible_role: Role accountable for remediation
        target_completion_date: Target date in format YYYY-MM-DD
        resources_required: Budget, tools, or personnel required
        milestones: List of milestone steps toward remediation
        sprs_point_value: SPRS point value impact of this practice (0-5)

    Returns:
        Formatted POA&M entry suitable for SPRS submission and assessor review
    """
    ms = milestones or []
    return generate_poam_entry(
        org=organization_name,
        practice_num=practice_number,
        practice_title=practice_title,
        weakness=weakness_description,
        root_cause=root_cause,
        remediation=remediation_plan,
        responsible=responsible_role,
        target_date=target_completion_date,
        resources=resources_required,
        milestones=ms,
        sprs_points=sprs_point_value,
    )


if __name__ == "__main__":
    mcp.run()
