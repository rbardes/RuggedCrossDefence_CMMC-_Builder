"""
CMMC Scoping Advisor MCP Server
Rugged Cross Defense LLC | vCISO RJ
Defensible scoping for Defense Industrial Base organizations.
"""

from mcp.server.fastmcp import FastMCP
from tools.contract_analyzer import analyze_contract_data
from tools.asset_categorizer import categorize_asset_list
from tools.cui_mapper import build_cui_dataflow
from tools.scope_drafter import draft_boundary_statement, generate_ssp_scope_section
from tools.questionnaire_generator import generate_scoping_questionnaire

mcp = FastMCP(
    "cmmc-scoping-advisor",
    instructions=(
        "You are a CMMC Certified Assessor level scoping advisor operating under "
        "CAP v2.0 methodology. You help Organizational Seeking Certification (OSC) "
        "personnel define defensible assessment boundaries, categorize assets, map "
        "CUI data flows, and produce SSP scope documentation. Always apply examine / "
        "interview / test framing. Never guess CMMC level without contract clause evidence."
    ),
)


# ─────────────────────────────────────────────
# TOOL 1: Determine CMMC Level
# ─────────────────────────────────────────────
@mcp.tool()
def determine_cmmc_level(
    dfars_clauses: list[str],
    handles_cui: bool,
    handles_fci: bool,
    contract_description: str = "",
    dod_prime_or_sub: str = "unknown",
) -> str:
    """
    Determine the applicable CMMC level based on contract clauses and CUI/FCI handling.

    Args:
        dfars_clauses: List of DFARS clause numbers present in the contract
                       (e.g. ['252.204-7012', '252.204-7019', '252.204-7021'])
        handles_cui: Whether the organization processes, stores, or transmits CUI
        handles_fci: Whether the organization handles Federal Contract Information
        contract_description: Optional plain-language description of contract work
        dod_prime_or_sub: 'prime', 'subcontractor', or 'unknown'

    Returns:
        Markdown report with CMMC level determination and rationale
    """
    return analyze_contract_data(
        dfars_clauses=dfars_clauses,
        handles_cui=handles_cui,
        handles_fci=handles_fci,
        contract_description=contract_description,
        dod_prime_or_sub=dod_prime_or_sub,
    )


# ─────────────────────────────────────────────
# TOOL 2: Generate Scoping Questionnaire
# ─────────────────────────────────────────────
@mcp.tool()
def generate_scoping_questionnaire(
    organization_name: str,
    cmmc_level: int,
    environment_types: list[str],
    known_asset_categories: list[str] = None,
) -> str:
    """
    Generate a CMMC scoping questionnaire tailored to the OSC environment.

    Args:
        organization_name: Name of the organization being scoped
        cmmc_level: Target CMMC level (1 or 2)
        environment_types: List of environment types present
                           Options: 'on-premise', 'cloud', 'gcc-high', 'azure-commercial',
                                    'microsoft-365', 'aws-govcloud', 'hybrid', 'ot-ics'
        known_asset_categories: Optional pre-identified asset types to focus questions

    Returns:
        Structured interview questionnaire with examine/interview/test guidance
    """
    known = known_asset_categories or []
    return generate_scoping_questionnaire(
        org_name=organization_name,
        cmmc_level=cmmc_level,
        environments=environment_types,
        known_assets=known,
    )


# ─────────────────────────────────────────────
# TOOL 3: Categorize Assets
# ─────────────────────────────────────────────
@mcp.tool()
def categorize_assets(
    asset_list: list[dict],
    cmmc_level: int,
    cui_present: bool = True,
) -> str:
    """
    Classify assets into CMMC scope categories per CAP v2.0.

    Each asset dict should contain:
      - name (str): Asset identifier or hostname
      - type (str): workstation | server | network | cloud | mobile | ot | saas | people
      - touches_cui (bool): Whether asset processes/stores/transmits CUI
      - touches_fci (bool): Whether asset handles FCI
      - description (str, optional): Free-text description

    Args:
        asset_list: List of asset dictionaries as described above
        cmmc_level: Target CMMC level (1 or 2)
        cui_present: Whether CUI is present in the environment

    Returns:
        Asset categorization table with scope determination and rationale
    """
    return categorize_asset_list(
        assets=asset_list,
        cmmc_level=cmmc_level,
        cui_present=cui_present,
    )


# ─────────────────────────────────────────────
# TOOL 4: Map CUI Data Flow
# ─────────────────────────────────────────────
@mcp.tool()
def map_cui_dataflow(
    organization_name: str,
    cui_categories: list[str],
    entry_points: list[str],
    processing_systems: list[str],
    storage_locations: list[str],
    exit_points: list[str],
    external_parties: list[str] = None,
) -> str:
    """
    Build a CUI data flow narrative and diagram description for scoping documentation.

    Args:
        organization_name: OSC name
        cui_categories: CUI category types (e.g. 'CTI', 'ITAR', 'Export Controlled',
                        'Naval Nuclear Propulsion', 'Unclassified Technical Data')
        entry_points: How CUI enters the environment (e.g. 'DoD portal', 'email', 'SFTP')
        processing_systems: Systems where CUI is actively processed or used
        storage_locations: Where CUI is stored at rest
        exit_points: How CUI leaves or is transmitted out
        external_parties: Third parties who receive or send CUI

    Returns:
        CUI data flow narrative, boundary description, and external dependency table
    """
    ext = external_parties or []
    return build_cui_dataflow(
        org=organization_name,
        cui_cats=cui_categories,
        entry=entry_points,
        processing=processing_systems,
        storage=storage_locations,
        exits=exit_points,
        external=ext,
    )


# ─────────────────────────────────────────────
# TOOL 5: Draft Scope Boundary Statement
# ─────────────────────────────────────────────
@mcp.tool()
def draft_scope_boundary(
    organization_name: str,
    cmmc_level: int,
    in_scope_systems: list[str],
    out_of_scope_systems: list[str],
    contractor_risk_managed_assets: list[str] = None,
    cloud_service_providers: list[str] = None,
    external_service_providers: list[str] = None,
) -> str:
    """
    Generate a formal scope boundary statement suitable for SSP and assessor review.

    Args:
        organization_name: OSC name
        cmmc_level: Target CMMC level (1 or 2)
        in_scope_systems: Systems confirmed within the CMMC assessment boundary
        out_of_scope_systems: Systems explicitly excluded with rationale implied by name
        contractor_risk_managed_assets: CRMAs per CAP v2.0 definition
        cloud_service_providers: CSPs in use (must be FedRAMP Authorized or equivalent)
        external_service_providers: ESPs providing security services

    Returns:
        Formal scope boundary statement in assessment-ready format
    """
    crma = contractor_risk_managed_assets or []
    csps = cloud_service_providers or []
    esps = external_service_providers or []
    return draft_boundary_statement(
        org=organization_name,
        level=cmmc_level,
        in_scope=in_scope_systems,
        out_of_scope=out_of_scope_systems,
        crma=crma,
        csps=csps,
        esps=esps,
    )


# ─────────────────────────────────────────────
# TOOL 6: Generate SSP Scope Section
# ─────────────────────────────────────────────
@mcp.tool()
def generate_ssp_scope_section(
    organization_name: str,
    cmmc_level: int,
    system_name: str,
    system_description: str,
    authorization_boundary_description: str,
    network_architecture_summary: str,
    data_flows_summary: str,
    users_count: int = 0,
    administrators_count: int = 0,
    hardware_count: int = 0,
    software_count: int = 0,
) -> str:
    """
    Generate a complete SSP scope and system description section.

    Args:
        organization_name: OSC name
        cmmc_level: Target CMMC level (1 or 2)
        system_name: Name of the system or environment being documented
        system_description: Plain-language description of what the system does
        authorization_boundary_description: Narrative of what is inside the boundary
        network_architecture_summary: High-level network architecture description
        data_flows_summary: Summary of how data flows through the system
        users_count: Number of regular users
        administrators_count: Number of privileged/admin users
        hardware_count: Approximate number of hardware components
        software_count: Approximate number of software components

    Returns:
        Complete SSP scope section in NIST SP 800-171 format
    """
    return generate_ssp_scope_section(
        org=organization_name,
        level=cmmc_level,
        system_name=system_name,
        system_desc=system_description,
        boundary_desc=authorization_boundary_description,
        network_summary=network_architecture_summary,
        data_flows=data_flows_summary,
        users=users_count,
        admins=administrators_count,
        hw_count=hardware_count,
        sw_count=software_count,
    )


if __name__ == "__main__":
    mcp.run()
