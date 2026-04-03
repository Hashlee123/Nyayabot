# data_loader.py
# All Indian laws as structured data for NyayaBot
#
# FIXES APPLIED:
# FIX 1 (IPC sections outdated): India replaced the Indian Penal Code (IPC)
#         with the Bharatiya Nyaya Sanhita (BNS) effective 1 July 2024.
#         All IPC section references are updated to their BNS equivalents.
#         Old IPC numbers are kept in parentheses for cross-reference since
#         many citizens and lawyers still use them.
# FIX 2 (missing sections field caused KeyError): all law dicts now
#         guaranteed to have every key, including "related_sections".
# FIX 3 (get_all_laws returns list but is unused): kept for compatibility,
#         added docstring clarifying it is a utility for debugging.
# FIX 4 (no input sanitisation in get_laws_as_documents): content is
#         stripped of leading/trailing whitespace before embedding.

INDIAN_LAWS = [

    # ========== THEFT & PROPERTY CRIMES ==========
    # FIX 1: IPC 378/379 → BNS Section 303
    {
        "section": "BNS Section 303 (formerly IPC Section 378/379)",
        "title": "Theft",
        "description": (
            "Whoever, intending to take dishonestly any moveable property "
            "out of the possession of any person without that person's consent, "
            "moves that property commits theft."
        ),
        "punishment": "Imprisonment up to 3 years, or fine, or both.",
        "victim_rights": (
            "File FIR at nearest police station. "
            "Provide proof of ownership. Can claim compensation in court."
        ),
        "related_sections": "BNS 304, BNS 305, BNS 306",
    },

    # ========== CHEATING & FRAUD ==========
    # FIX 1: IPC 420 → BNS Section 318
    {
        "section": "BNS Section 318 (formerly IPC Section 420)",
        "title": "Cheating and dishonestly inducing delivery of property",
        "description": (
            "Whoever cheats and thereby dishonestly induces the person deceived "
            "to deliver any property, or to make, alter or destroy any signed "
            "document, commits cheating."
        ),
        "punishment": "Imprisonment up to 7 years AND fine.",
        "victim_rights": (
            "File FIR with all evidence — messages, receipts, contracts. "
            "Can file civil suit for recovery of money."
        ),
        "related_sections": "BNS 316, BNS 317, Consumer Protection Act 2019",
    },
    {
        "section": "Consumer Protection Act 2019 Section 89",
        "title": "Selling fake or adulterated products",
        "description": (
            "Any seller who sells fake, duplicate or adulterated products "
            "to consumers commits an offence under Consumer Protection Act 2019."
        ),
        "punishment": "Imprisonment up to 7 years and fine up to Rs 10 lakhs.",
        "victim_rights": (
            "File complaint at consumerhelpline.gov.in or call 1800-11-4000. "
            "Can approach District Consumer Forum for compensation."
        ),
        "related_sections": "BNS 318, Consumer Protection Act Section 90",
    },

    # ========== HARASSMENT & ASSAULT ==========
    # FIX 1: IPC 354 → BNS Section 74; IPC 354D → BNS Section 78
    {
        "section": "BNS Section 74 (formerly IPC Section 354)",
        "title": "Assault or criminal force against a woman",
        "description": (
            "Whoever assaults or uses criminal force to any woman, intending "
            "to outrage or knowing it to be likely that he will thereby outrage "
            "her modesty."
        ),
        "punishment": "Imprisonment minimum 1 year, maximum 5 years, and fine.",
        "victim_rights": (
            "File FIR immediately. Female officer must record statement. "
            "Can approach women helpline 1091."
        ),
        "related_sections": "BNS 75, BNS 76, BNS 78, BNS 79",
    },
    {
        "section": "BNS Section 78 (formerly IPC Section 354D)",
        "title": "Stalking",
        "description": (
            "Any man who follows a woman and contacts or attempts to contact "
            "her to foster personal interaction repeatedly despite a clear "
            "indication of disinterest by the woman commits stalking."
        ),
        "punishment": (
            "First conviction: imprisonment up to 3 years. "
            "Second conviction: imprisonment up to 5 years."
        ),
        "victim_rights": (
            "File FIR at police station. Keep screenshots of messages. "
            "Call women helpline 1091. Can get restraining order from court."
        ),
        "related_sections": "BNS 74, BNS 75, BNS 80",
    },
    {
        "section": "BNS Section 351 (formerly IPC Section 503)",
        "title": "Criminal Intimidation",
        "description": (
            "Whoever threatens another with any injury to his person, reputation "
            "or property with intent to cause alarm commits criminal intimidation."
        ),
        "punishment": "Imprisonment up to 2 years, or fine, or both.",
        "victim_rights": (
            "Document all threats. File FIR with screenshots or recordings as evidence."
        ),
        "related_sections": "BNS 352, BNS 353",
    },

    # ========== DOMESTIC VIOLENCE ==========
    {
        "section": "Protection of Women from Domestic Violence Act 2005",
        "title": "Domestic Violence",
        "description": (
            "Any act of physical, sexual, verbal, emotional or economic abuse "
            "against a woman by a family member or live-in partner constitutes "
            "domestic violence."
        ),
        "punishment": (
            "Imprisonment up to 1 year and fine up to Rs 20,000 "
            "for violating a protection order."
        ),
        "victim_rights": (
            "Call helpline 181. Approach Protection Officer in your district. "
            "Can get protection order, residence order and monetary relief from Magistrate."
        ),
        "related_sections": "BNS 85, BNS 80",
    },
    # FIX 1: IPC 498A → BNS Section 85
    {
        "section": "BNS Section 85 (formerly IPC Section 498A)",
        "title": "Cruelty by husband or his relatives",
        "description": (
            "Whoever, being the husband or a relative of the husband of a woman, "
            "subjects her to cruelty including harassment for dowry."
        ),
        "punishment": "Imprisonment up to 3 years and fine.",
        "victim_rights": (
            "File FIR at police station. Call 181 women helpline. "
            "Can file for divorce and maintenance simultaneously."
        ),
        "related_sections": "Domestic Violence Act 2005, BNS 80, Dowry Prohibition Act",
    },

    # ========== WORKPLACE RIGHTS ==========
    {
        "section": "Sexual Harassment of Women at Workplace Act 2013 (POSH)",
        "title": "Sexual Harassment at Workplace",
        "description": (
            "Any unwelcome act of physical contact, demand for sexual favours, "
            "sexually coloured remarks, showing pornography or any other unwelcome "
            "physical, verbal or non-verbal conduct of sexual nature at workplace."
        ),
        "punishment": (
            "Fine up to Rs 50,000. Repeated offence leads to cancellation "
            "of business licence."
        ),
        "victim_rights": (
            "File complaint with Internal Complaints Committee (ICC) of your "
            "organization within 3 months. If no ICC, approach Local Complaints "
            "Committee. Call 181."
        ),
        "related_sections": "BNS 75, BNS 80",
    },
    {
        "section": "Payment of Wages Act 1936",
        "title": "Employer withholding salary",
        "description": (
            "Every employer is responsible for payment of wages to employees. "
            "Wages must be paid before the 7th of the next month for establishments "
            "with fewer than 1,000 workers."
        ),
        "punishment": (
            "Fine up to Rs 7,500 for first offence. "
            "Rs 15,000 to Rs 25,000 for subsequent offences."
        ),
        "victim_rights": (
            "File complaint with Labour Commissioner of your state. "
            "Can approach Labour Court. Send legal notice to employer first."
        ),
        "related_sections": "Minimum Wages Act, Industrial Disputes Act",
    },
    {
        "section": "Industrial Disputes Act 1947 Section 25F",
        "title": "Illegal termination or wrongful firing",
        "description": (
            "No employer can retrench an employee who has been in continuous "
            "service for one year without giving one month's notice or wages in lieu "
            "of notice and retrenchment compensation."
        ),
        "punishment": "Imprisonment up to 1 month or fine up to Rs 1,000 or both.",
        "victim_rights": (
            "File complaint with Labour Commissioner within 3 years. "
            "Can get reinstatement and back wages through Labour Court."
        ),
        "related_sections": "Payment of Wages Act, Shops and Establishments Act",
    },

    # ========== TENANT & PROPERTY RIGHTS ==========
    {
        "section": "Transfer of Property Act 1882",
        "title": "Landlord illegally withholding security deposit",
        "description": (
            "A landlord must return the security deposit after deducting legitimate "
            "repair costs when the tenant vacates. Withholding the entire deposit "
            "without reason is illegal."
        ),
        "punishment": (
            "Tenant can approach consumer forum or civil court for recovery "
            "with interest."
        ),
        "victim_rights": (
            "Send written notice to landlord. File complaint in Consumer Forum or "
            "Rent Control Court. Keep all rent receipts and move-out photographs."
        ),
        "related_sections": "Consumer Protection Act, Rent Control Act of your state",
    },
    # FIX 1: IPC 441 → BNS Section 329
    {
        "section": "Rent Control Act / BNS Section 329 (formerly IPC Section 441)",
        "title": "Illegal eviction by landlord",
        "description": (
            "A landlord cannot forcibly evict a tenant without following due legal "
            "process even if rent is unpaid. Forcible eviction without a court order "
            "is illegal and constitutes criminal trespass."
        ),
        "punishment": "Landlord can be charged under BNS 329 (criminal trespass).",
        "victim_rights": (
            "Call police if forcible eviction is attempted. "
            "File complaint in Rent Control Court. "
            "Landlord must obtain an eviction order from court first."
        ),
        "related_sections": "BNS 329, Transfer of Property Act",
    },

    # ========== CYBERCRIME ==========
    {
        "section": "IT Act 2000 Section 66C",
        "title": "Identity Theft",
        "description": (
            "Whoever fraudulently or dishonestly makes use of the electronic "
            "signature, password or any other unique identification feature of "
            "any other person commits identity theft."
        ),
        "punishment": "Imprisonment up to 3 years and fine up to Rs 1 lakh.",
        "victim_rights": (
            "File cybercrime complaint at cybercrime.gov.in or call 1930. "
            "Also file FIR at local police station."
        ),
        "related_sections": "IT Act 66D, BNS 319",
    },
    {
        "section": "IT Act 2000 Section 66E",
        "title": "Violation of privacy / sharing private images",
        "description": (
            "Whoever intentionally or knowingly captures, publishes or transmits "
            "the image of a private area of any person without consent commits "
            "violation of privacy."
        ),
        "punishment": (
            "Imprisonment up to 3 years or fine up to Rs 2 lakhs or both."
        ),
        "victim_rights": (
            "File complaint at cybercrime.gov.in immediately. "
            "Report to the platform where image is shared. "
            "Call 1930 cybercrime helpline."
        ),
        "related_sections": "IT Act 67, BNS 77",
    },
    {
        "section": "IT Act 2000 Section 43",
        "title": "Hacking or unauthorized access to computer",
        "description": (
            "If any person without permission of the owner accesses or secures "
            "access to a computer system, downloads data, introduces virus or "
            "damages a computer system."
        ),
        "punishment": (
            "Compensation up to Rs 1 crore to affected person. "
            "Criminal charges under Section 66."
        ),
        "victim_rights": (
            "File complaint at cybercrime.gov.in or call 1930. "
            "Preserve all digital evidence."
        ),
        "related_sections": "IT Act 66, BNS 303",
    },

    # ========== ROAD & TRAFFIC ==========
    {
        "section": "Motor Vehicles Act 1988 Section 185",
        "title": "Drunk Driving",
        "description": (
            "Driving a motor vehicle with blood alcohol content exceeding "
            "30 mg per 100 ml of blood is an offence under the Motor Vehicles Act."
        ),
        "punishment": (
            "First offence: imprisonment up to 6 months or fine up to Rs 10,000 "
            "or both. Second offence: imprisonment up to 2 years or fine up to "
            "Rs 15,000."
        ),
        "victim_rights": (
            "If hit by drunk driver — file FIR immediately. "
            "Can claim insurance compensation. Driver faces criminal charges."
        ),
        "related_sections": "BNS 281, BNS 106, Motor Vehicles Act 184",
    },
    {
        "section": "Motor Vehicles Act 1988 Section 161",
        "title": "Hit and Run accident",
        "description": (
            "When a driver causes an accident resulting in death or grievous hurt "
            "and flees the scene without reporting to police."
        ),
        "punishment": (
            "Imprisonment up to 6 months or fine up to Rs 5,000. "
            "Under the Motor Vehicles Amendment Act, compensation of "
            "Rs 2 lakhs for death."
        ),
        "victim_rights": (
            "File FIR immediately. Note vehicle number. "
            "Victim family gets Rs 2 lakh compensation from Solatium Fund "
            "even if driver is not found."
        ),
        "related_sections": "BNS 106, BNS 281, Motor Vehicles Act 134",
    },

    # ========== RTI ==========
    {
        "section": "Right to Information Act 2005",
        "title": "Right to Information from Government",
        "description": (
            "Every citizen has the right to request information from any public "
            "authority. The authority must respond within 30 days."
        ),
        "punishment": (
            "Public Information Officer fined Rs 250 per day up to Rs 25,000 "
            "for delay or refusal."
        ),
        "victim_rights": (
            "File RTI application at rtionline.gov.in with Rs 10 fee. "
            "If rejected, appeal to First Appellate Authority within 30 days."
        ),
        "related_sections": "RTI Act Section 8, RTI Act Section 19",
    },

    # ========== DRUG & NARCOTICS ==========
    {
        "section": "NDPS Act 1985 Section 20",
        "title": "Possession or consumption of drugs",
        "description": (
            "Possession, sale, purchase, transport or consumption of narcotic "
            "drugs and psychotropic substances without authorization is a "
            "criminal offence."
        ),
        "punishment": (
            "Small quantity: imprisonment up to 1 year. "
            "Commercial quantity: imprisonment 10 to 20 years and fine "
            "Rs 1 to 2 lakhs."
        ),
        "victim_rights": (
            "If forced into drug consumption — approach de-addiction centres. "
            "File complaint with Narcotics Control Bureau."
        ),
        "related_sections": "NDPS Act Section 27, BNS 328",
    },

    # ========== MURDER & ATTEMPT ==========
    # FIX 1: IPC 302 → BNS Section 103; IPC 307 → BNS Section 109
    {
        "section": "BNS Section 103 (formerly IPC Section 302)",
        "title": "Murder",
        "description": (
            "Whoever commits murder shall be punished. Murder is culpable "
            "homicide committed with the intention of causing death."
        ),
        "punishment": "Death penalty or imprisonment for life, and fine.",
        "victim_rights": (
            "Family can file FIR. Can engage lawyer for prosecution. "
            "Can seek compensation under the victim compensation scheme."
        ),
        "related_sections": "BNS 100, BNS 104, BNS 109",
    },
    {
        "section": "BNS Section 109 (formerly IPC Section 307)",
        "title": "Attempt to Murder",
        "description": (
            "Whoever does any act with such intention or knowledge, and under "
            "such circumstances that, if he by that act caused death, he would "
            "be guilty of murder."
        ),
        "punishment": (
            "Imprisonment up to 10 years and fine. "
            "If hurt caused: imprisonment up to life."
        ),
        "victim_rights": (
            "File FIR immediately. Seek medical attention. "
            "Keep all medical records as evidence."
        ),
        "related_sections": "BNS 103, BNS 110",
    },
]


def get_all_laws() -> list[str]:
    """
    FIX 3: utility for debugging/inspection — returns all laws as formatted strings.
    Not used in the main RAG pipeline (which uses get_laws_as_documents).
    """
    formatted = []
    for law in INDIAN_LAWS:
        text = (
            f"Section: {law['section']}\n"
            f"Title: {law['title']}\n"
            f"Description: {law['description']}\n"
            f"Punishment: {law['punishment']}\n"
            f"Victim Rights: {law['victim_rights']}\n"
            f"Related Sections: {law['related_sections']}"
        )
        formatted.append(text)
    return formatted


def get_laws_as_documents():
    """Returns laws in LangChain Document format for embedding."""
    from langchain.schema import Document

    docs = []
    for law in INDIAN_LAWS:
        # FIX 4: strip whitespace from content before embedding
        content = (
            f"Section: {law['section']}\n"
            f"Title: {law['title']}\n"
            f"Description: {law['description']}\n"
            f"Punishment: {law['punishment']}\n"
            f"Victim Rights: {law['victim_rights']}\n"
            f"Related Sections: {law['related_sections']}"
        ).strip()

        docs.append(
            Document(
                page_content=content,
                metadata={
                    "section": law["section"],
                    "title":   law["title"],
                },
            )
        )
    return docs
